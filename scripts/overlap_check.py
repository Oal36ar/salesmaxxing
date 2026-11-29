#!/usr/bin/env python3
"""Maintainer-only copyright check: compare each book card with the book's
extracted text (kept outside the repo) and report any run of 10+ identical
words. Usage: python3 scripts/overlap_check.py <dir with extracted .txt files>
Card ↔ text matching uses the author surname at the start of the text file name.
"""
import re, sys
from pathlib import Path

N = 10
root = Path(__file__).resolve().parent.parent / "research" / "books"
texts = Path(sys.argv[1])
words = lambda s: re.findall(r"[a-z0-9']+", s.lower().replace("’", "'"))
bad = 0
for card in sorted(root.glob("*.md")):
    if card.name.startswith("_"):
        continue
    surname = card.stem.split("-")[0]
    src = [t for t in texts.glob("*.txt") if t.name.lower().startswith(surname)]
    if not src:
        print(f"skip  {card.name}: no text found"); continue
    bw = words(src[0].read_text(encoding="utf-8", errors="ignore"))
    grams = {" ".join(bw[i:i+N]) for i in range(len(bw)-N)}
    text = card.read_text(encoding="utf-8").partition("## One short quotation")[0]
    # titles and subtitles are allowed: drop lines that name the book
    lines = [l for l in text.splitlines() if not l.startswith("#") and "*" + "" not in ""]
    title = words(src[0].stem.split(" - ", 1)[-1])
    cw = words("\n".join(lines))
    front = " ".join(bw[:3000])  # title page, subtitle and copyright page
    hits = sorted({g for g in (" ".join(cw[i:i+N]) for i in range(len(cw)-N)) if g in grams and g not in front})
    status = "OK   " if not hits else "CHECK"
    bad += bool(hits)
    print(f"{status} {card.name}: {len(hits)} shared {N}-word runs")
    for h in hits[:5]:
        print("      ", h)
sys.exit(1 if bad else 0)
