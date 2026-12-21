#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""preview_png.py — rasteriserer masterdesign-dokumenter til PNG.

Samme layoutmotor som scripts/preview_docx.py (linjebrydning, sidebrud,
tabeller, bannere), men i stedet for en PDF tegnes siderne med Pillow, så
ansøgningsdokumentet kan læses visuelt side for side.

Brug:
    python3 scripts/preview_png.py <fil.docx> /tmp/ud/prefix
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont          # noqa: E402
from docx import Document                              # noqa: E402
from docx.oxml.ns import qn                            # noqa: E402
from docx.text.paragraph import Paragraph              # noqa: E402
import preview_docx as P                               # noqa: E402

# High resolution avoids hinted glyph-width artefacts in bold table text.
SCALE = 4.0
FONT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                        'assets', 'fonts')
FONT_FILES = {
    'Carlito': 'Carlito-Regular.ttf',
    'Carlito-Bold': 'Carlito-Bold.ttf',
    'Carlito-Italic': 'Carlito-Italic.ttf',
}
_cache = {}


def font(name, size):
    key = (name, round(size, 2))
    if key not in _cache:
        _cache[key] = ImageFont.truetype(os.path.join(FONT_DIR, FONT_FILES[name]),
                                         int(round(size * SCALE)))
    return _cache[key]


class Raster:
    def __init__(self, out_prefix, margins):
        self.prefix = out_prefix
        self.ml, self.mr, self.mt, self.mb = margins
        self.width = P.PAGE_W - self.ml - self.mr
        self.left = self.ml
        self.y = P.PAGE_H - self.mt
        self.page = 1
        self.images = []
        self.img = None
        self.dr = None
        self.new_page(first=True)

    def new_page(self, first=False):
        if not first:
            self.images[-1].save('%s-%d.png' % (self.prefix, self.page))
            self.page += 1
        self.img = Image.new('RGB', (int(P.PAGE_W * SCALE), int(P.PAGE_H * SCALE)),
                             'white')
        self.dr = ImageDraw.Draw(self.img)
        self.images.append(self.img)
        self.y = P.PAGE_H - self.mt

    def save(self):
        self.images[-1].save('%s-%d.png' % (self.prefix, self.page))

    def need(self, h):
        if self.y - h < self.mb:
            self.new_page()

    def px(self, x, y):
        """docx-punkt -> pixel (y vendt)."""
        return (x * SCALE, (P.PAGE_H - y) * SCALE)

    def rect(self, x, y, w, h, fill):
        x0, y0 = self.px(x, y)
        x1, y1 = self.px(x + w, y - h)
        self.dr.rectangle([x0, y0, x1, y1], fill=fill)

    def text(self, x, y, s, fontname, size, color):
        # reportlabs drawString y er basalinje -> PIL anchor 'ls'
        self.dr.text(self.px(x, y), s, font=font(fontname, size), fill=color,
                     anchor='ls')

    # ---------------------------------------------------------------- tekst
    def draw_para(self, p, x_offset=0.0):
        info = P.para_info(p)
        width = self.width - info['left'] - x_offset
        self.y -= info['before']
        tokens = P.tokenize(info['runs'])
        if not tokens:
            self.y -= (info['line'] or 12.0) + info['after']
            return
        lines = P.wrap(tokens, width)
        lh = info['line'] or (max(t[2] for t in tokens) * 1.22)
        for ln in lines:
            self.need(lh)
            x = self.left + x_offset + info['left']
            cx = x
            for (text, fname, size, color, cs) in ln:
                self.text(cx, self.y - size * 0.80, text, fname, size, '#' + color)
                # Use the raster font metrics so bold glyph widths and spaces
                # are not collapsed by ReportLab/Pillow rounding differences.
                cx += font(fname, size).getlength(text) / SCALE + cs * len(text)
            self.y -= lh
        self.y -= info['after']

    # -------------------------------------------------------------- tabeller
    def draw_banner_table(self, tbl, indent_tw):
        rows = tbl.findall(qn('w:tr'))
        for tr in rows:
            tc = tr.findall(qn('w:tc'))[0]
            tcPr = P.w(tc, 'tcPr')
            margins = {'top': 0.0, 'left': 0.0, 'bottom': 0.0, 'right': 0.0}
            if tcPr is not None:
                mar = P.w(tcPr, 'tcMar')
                if mar is not None:
                    for side in margins:
                        e = P.w(mar, side)
                        if e is not None:
                            margins[side] = int(e.get(qn('w:w'), 0)) * P.TW
            paras = tc.findall(qn('w:p'))
            x = self.left + indent_tw * P.TW
            width = self.width - indent_tw * P.TW
            inner = width - margins['left'] - margins['right']
            total = margins['top'] + margins['bottom']
            for p in paras:
                info = P.para_info(p)
                total += info['before'] + info['after']
                toks = P.tokenize(info['runs'])
                if toks:
                    lh = info['line'] or (max(t[2] for t in toks) * 1.22)
                    total += lh * len(P.wrap(toks, inner))
                else:
                    total += 10.0
            self.need(total)
            fill = '#002B5C'
            if tcPr is not None and P.w(tcPr, 'shd') is not None:
                fill = '#' + P.w(tcPr, 'shd').get(qn('w:fill'), '002B5C')
            self.rect(x, self.y, width, total, fill)
            self.y -= margins['top']
            for p in paras:
                info = P.para_info(p)
                self.y -= info['before']
                toks = P.tokenize(info['runs'])
                if not toks:
                    self.y -= 10.0
                    continue
                lh = info['line'] or (max(t[2] for t in toks) * 1.22)
                for ln in P.wrap(toks, inner):
                    cx = x + margins['left']
                    for (text, fname, size, color, cs) in ln:
                        self.text(cx, self.y - size * 0.80, text, fname, size,
                                  '#' + color)
                        # Use the raster font metrics so bold glyph widths and spaces
                        # are not collapsed by ReportLab/Pillow rounding differences.
                        cx += font(fname, size).getlength(text) / SCALE + cs * len(text)
                    self.y -= lh
                self.y -= info['after']
            self.y -= margins['bottom']

    def draw_models_table(self, tbl, indent_tw):
        grid = [int(g.get(qn('w:w'))) * P.TW
                for g in tbl.find(qn('w:tblGrid')).findall(qn('w:gridCol'))]
        x0 = self.left + indent_tw * P.TW
        for tr in tbl.findall(qn('w:tr')):
            cells = tr.findall(qn('w:tc'))
            span = 2 if len(cells) == 1 else 1
            heights, contents = [], []
            for ci, tc in enumerate(cells):
                tcPr = P.w(tc, 'tcPr')
                fill = '#FFFFFF'
                if tcPr is not None:
                    shd = P.w(tcPr, 'shd')
                    if shd is not None:
                        fill = '#' + shd.get(qn('w:fill'), 'FFFFFF')
                cw = sum(grid[:span]) if span == 2 else grid[ci]
                inner = cw - 10.0
                h_row, lines_all = 0.0, []
                for p in tc.findall(qn('w:p')):
                    info = P.para_info(p)
                    toks = P.tokenize(info['runs'])
                    lines = P.wrap(toks, inner) if toks else [[]]
                    h_row += info['before'] + info['after'] + len(lines) * (info['line'] or 11.0)
                    lines_all.append((info, lines))
                heights.append(h_row)
                contents.append((cw, inner, fill, lines_all))
            h_total = max(heights)
            self.need(h_total)
            x = x0
            for ci, (cw, inner, fill, lines_all) in enumerate(contents):
                self.rect(x, self.y, cw, h_total, fill)
                yy = self.y
                for info, lines in lines_all:
                    yy -= info['before']
                    for ln in lines:
                        cx = x + 5.0
                        for (text, fname, size, color, cs) in ln:
                            self.text(cx, yy - size * 0.80, text, fname, size, '#' + color)
                            # Use the raster font metrics so bold glyph widths and spaces
                            # are not collapsed by ReportLab/Pillow rounding differences.
                            cx += font(fname, size).getlength(text) / SCALE + cs * len(text)
                        yy -= info['line'] or 11.0
                    yy -= info['after']
                x += cw
            self.dr.line([self.px(x0, self.y), self.px(x0 + sum(grid), self.y)],
                         fill='#BBBBBB', width=1)
            self.y -= h_total


def main():
    src = sys.argv[1]
    prefix = sys.argv[2] if len(sys.argv) > 2 else '/tmp/preview'
    os.makedirs(os.path.dirname(prefix) or '.', exist_ok=True)
    d = Document(src)
    s = d.sections[0]
    margins = (s.left_margin.pt, s.right_margin.pt, s.top_margin.pt, s.bottom_margin.pt)
    r = Raster(prefix, margins)
    blocks = [c for c in d.element.body.iterchildren() if c.tag.split('}')[1] in ('p', 'tbl')]

    def keeps(c):
        if c is None:
            return False
        if c.tag.endswith('tbl'):
            return True
        return P.para_info(c)['keep']

    for bi, child in enumerate(blocks):
        nxt = blocks[bi + 1] if bi + 1 < len(blocks) else None
        tag = child.tag.split('}')[1]
        if tag == 'tbl':
            tbl = child
            rows = tbl.findall(qn('w:tr'))
            tc0 = rows[0].findall(qn('w:tc'))[0]
            shd = P.w(P.w(tc0, 'tcPr'), 'shd')
            fill = shd.get(qn('w:fill'), '') if shd is not None else ''
            indent = int(P.w(P.w(tbl, 'tblPr'), 'tblInd').get(qn('w:w'), '0'))
            if fill == '002B5C' and len(tc0.findall(qn('w:p'))) > 1:
                r.draw_banner_table(tbl, indent)
            elif len(tbl.findall(qn('w:tblGrid'))[0].findall(qn('w:gridCol'))) == 2:
                r.draw_models_table(tbl, indent)
            else:
                h = P.measure_banner(r, tbl, indent) if hasattr(P, 'measure_banner') else 0
                r.draw_banner_table(tbl, indent)
        else:
            p = Paragraph(child, d)
            if child.findall('.//' + qn('w:br')):
                r.new_page()
                continue
            if not p.text.strip():
                r.y -= 8
                continue
            r.draw_para(child)
    r.save()
    print('%s-1.png .. %s-%d.png' % (prefix, prefix, r.page))


if __name__ == '__main__':
    main()
