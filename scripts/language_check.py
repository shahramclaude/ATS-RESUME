#!/usr/bin/env python3
"""Sprogtjek: ét sprog pr. dokument, uden undtagelser.

Brugeren afviste 30.11.2026 en ansøgning, hvor den danske brødtekst indeholdt de
engelske kulturfraser ordret. policy_check kræver 100 % ordret gengivelse af
arbejdsgiverens udtryk, så et dokument på det forkerte sprog bliver uundgåeligt
en blanding af to sprog i samme sætning. Dette script er den blokerende gate,
der fanger det før commit.

Brug:
    python scripts/language_check.py output/Fil.docx --lang en
    python scripts/language_check.py output/Fil.docx --lang da

Exitkode 1 = dokumentet indeholder for mange ord fra det forkerte sprog.
Tærsklen er bevidst lav: enkelte fremmedord (produktnavne, "Lean", titler) er
fine, men en hel sætning eller et citat på det forkerte sprog er ikke.
"""
import argparse
import re
import sys

import docx

# Højfrekvente funktionsord. De optræder i næsten hver sætning på deres eget
# sprog og næsten aldrig som lån i det andet.
DA_WORDS = {
    "og", "at", "der", "som", "ikke", "med", "til", "fra", "skal", "bliver",
    "også", "eller", "men", "kan", "vil", "har", "er", "det", "den", "de",
    "en", "et", "på", "af", "om", "når", "hvad", "hvordan", "hvor", "jeg",
    "vi", "du", "han", "hun", "dem", "denne", "dette", "efter", "før", "ved",
    "kunne", "skulle", "være", "været", "blevet", "sådan", "fordi", "gennem",
    "mellem", "uden", "inden", "hver", "alle", "mange", "meget", "mere",
    "mindst", "samt", "hos", "siden", "altid", "aldrig", "gerne", "allerede",
}
EN_WORDS = {
    "the", "and", "of", "to", "in", "is", "that", "for", "with", "on", "as",
    "at", "by", "from", "this", "are", "be", "or", "an", "it", "we", "you",
    "not", "have", "has", "was", "were", "will", "would", "can", "could",
    "should", "when", "where", "which", "who", "what", "how", "why", "they",
    "their", "our", "your", "my", "its", "if", "then", "than", "so", "but",
    "into", "about", "over", "after", "before", "between", "each", "every",
    "more", "most", "some", "all", "also", "only", "still", "already",
}

# Ord der findes på begge sprog med samme stavemåde må ikke tælles som fejl.
# "for", "over", "have" og "by" er almindelige danske ord og står også på den
# engelske liste, så de kan ikke bruges som bevis i nogen af retningerne.
NEUTRAL = {"at", "de", "en", "et", "i", "a", "an", "to", "in", "is", "of",
           "for", "over", "have", "by", "so"}

# Forkortelser, der skrives ens på dansk og engelsk, og som ellers rammer
# EN_WORDS som almindelige engelske ord. "its" (engelsk pronomen) er den danske
# forkortelse ITS (intelligente transportsystemer) i store bogstaver; tjekket
# kigger på lowercase-tokens og kan ikke skelne dem.
# "it" er det engelske pronomen, men også den danske forkortelse IT (informationsteknologi),
# som bl.a. står i afdelingsnavnet "IT & Automation". Også her kan lowercase-token ikke skelne.
ACRONYMS = {"its", "it"}


def document_text(path):
    d = docx.Document(path)
    parts = [p.text for p in d.paragraphs]
    for t in d.tables:
        for row in t.rows:
            seen = set()
            for cell in row.cells:
                if id(cell._tc) in seen:
                    continue
                seen.add(id(cell._tc))
                parts.append(cell.text)
    for s in d.sections:
        for p in s.header.paragraphs:
            parts.append(p.text)
        for p in s.footer.paragraphs:
            parts.append(p.text)
    return "\n".join(parts)


def words(text):
    return re.findall(r"[a-zA-ZæøåÆØÅ]+", text.lower())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("docx_path")
    ap.add_argument("--lang", required=True, choices=["da", "en"],
                    help="sproget dokumentet SKAL være skrevet på")
    ap.add_argument("--max-wrong", type=int, default=3,
                    help="antal ord fra det forkerte sprog der tolereres (egennavne)")
    args = ap.parse_args()

    text = document_text(args.docx_path)
    toks = words(text)
    if not toks:
        print("✗ Kunne ikke læse tekst fra dokumentet.")
        return 1

    wrong_set = EN_WORDS if args.lang == "da" else DA_WORDS
    right_set = DA_WORDS if args.lang == "da" else EN_WORDS
    wrong_name = "engelsk" if args.lang == "da" else "dansk"

    wrong = [w for w in toks if w in wrong_set and w not in NEUTRAL and w not in ACRONYMS]
    right = [w for w in toks if w in right_set and w not in NEUTRAL]

    print(f"Dokument  : {args.docx_path}")
    print(f"Krav      : {args.lang.upper()}")
    print(f"Ord i alt : {len(toks)}")
    print(f"Ord på krævet sprog : {len(right)}")
    print(f"Ord på {wrong_name}  : {len(wrong)}")

    if len(wrong) > args.max_wrong:
        print(f"\n✗ Blandet sprog: {len(wrong)} {wrong_name} ord i et dokument, "
              f"der skal være {args.lang.upper()}.")
        counts = {}
        for w in wrong:
            counts[w] = counts.get(w, 0) + 1
        top = sorted(counts.items(), key=lambda kv: -kv[1])[:15]
        print("   Hyppigst: " + ", ".join(f"{w} x{c}" for w, c in top))
        # vis de sætninger der indeholder flest fremmedord
        sents = re.split(r"(?<=[.!?])\s+", text.replace("\n", " "))
        scored = []
        for s in sents:
            n = sum(1 for w in words(s) if w in wrong_set and w not in NEUTRAL)
            if n >= 3:
                scored.append((n, s.strip()))
        for n, s in sorted(scored, reverse=True)[:5]:
            print(f"   {n} ord: {s[:170]}")
        return 1

    print(f"\n✓ Sprogtjek bestået: dokumentet er {args.lang.upper()}, "
          f"og der er ingen blandet tekst.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
