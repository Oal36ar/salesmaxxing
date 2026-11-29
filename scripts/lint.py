#!/usr/bin/env python3
"""salesmaxxing lint: evidence, citations and copyright guards.

Checks
1. Every [E-###] cited anywhere exists in research/evidence-ledger.md.
2. Every [B-slug] / `B-slug` cited in skills exists as a book card.
3. In skills, any line with a percentage or a "study/research shows" phrase cites a source.
4. Book cards: at most one quotation, under 15 words; template sections present.
5. Nothing in the repo names a download site or ships book files.

Exit code 1 on any error. No dependencies beyond the standard library.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEDGER = ROOT / "research" / "evidence-ledger.md"
BOOKS = ROOT / "research" / "books"
SKILLS = ROOT / "skills"

# Names of unofficial book sites the repo must never mention live in a local, untracked file
# (scripts/.forbidden-sources, one regex per line), so the public repo doesn't name them either.
_FS = Path(__file__).resolve().parent / ".forbidden-sources"
_PATTERNS = [l.strip() for l in _FS.read_text().splitlines() if l.strip()] if _FS.exists() else []
FORBIDDEN = re.compile("|".join(_PATTERNS), re.I) if _PATTERNS else None
E_REF = re.compile(r"E-\d{3}")
B_REF = re.compile(r"B-[a-z0-9]+(?:-[a-z0-9]+)*")
NEEDS_CITE = re.compile(r"\d+(?:\.\d+)?\s?%|\b(studies|study|research|data)\s+(shows?|found|finds|suggests?)\b", re.I)
QUOTE = re.compile(r"(?:^|(?<=[\s(\[—]))[\"“](\S[^\"”\n]*?\S)[\"”](?=[\s.,;:)!?—]|$)", re.M)
CARD_SECTIONS = [
    "## The book in brief",
    "## Where the evidence comes from",
    "## The method, step by step",
    "## Plays salesmaxxing takes from it",
    "## When not to use it",
    "## Conflicts with other books",
    "## Ethics check",
]

errors: list[str] = []
warnings: list[str] = []


def rel(p: Path) -> str:
    return str(p.relative_to(ROOT))


def ledger_ids() -> set[str]:
    if not LEDGER.exists():
        errors.append("research/evidence-ledger.md is missing")
        return set()
    return set(re.findall(r"^### (E-\d{3})", LEDGER.read_text(encoding="utf-8"), re.M))


def card_ids() -> dict[str, Path]:
    ids: dict[str, Path] = {}
    for p in sorted(BOOKS.glob("*.md")):
        if p.name.startswith("_") or p.name == "README.md":
            continue
        m = re.search(r"\*\*Card:\*\*\s*`(B-[a-z0-9-]+)`", p.read_text(encoding="utf-8"))
        if not m:
            errors.append(f"{rel(p)}: no **Card:** `B-…` id line")
            continue
        ids[m.group(1)] = p
    return ids


def check_forbidden() -> None:
    for p in ROOT.rglob("*"):
        if ".git" in p.parts or not p.is_file():
            continue
        if p.suffix.lower() in {".pdf", ".epub", ".mobi", ".azw3"}:
            errors.append(f"{rel(p)}: book files must never be in the repo")
            continue
        if p.name in {"lint.py", "CLAUDE.local.md", ".gitignore", ".forbidden-sources"}:
            continue
        try:
            text = p.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        if FORBIDDEN and FORBIDDEN.search(text):
            errors.append(f"{rel(p)}: names a download site")


def check_cards(cards: dict[str, Path], eids: set[str]) -> None:
    for cid, p in cards.items():
        text = p.read_text(encoding="utf-8")
        for s in CARD_SECTIONS:
            if s not in text:
                errors.append(f"{rel(p)}: missing section '{s}'")
        body, _, quote_sec = text.partition("## One short quotation")
        for q in QUOTE.findall(body):
            if len(q.split()) >= 8:
                errors.append(f"{rel(p)}: quoted run of {len(q.split())} words outside the quotation section (max 7)")
        qlines = [l for l in quote_sec.splitlines()[1:] if re.search(r"[\"“]", l)]
        if len(qlines) > 1:
            errors.append(f"{rel(p)}: {len(qlines)} quotations in the quotation section (max 1)")
        for l in qlines:
            words = len(re.sub(r"\(ch\.[^)]*\)", "", l).split())
            if words >= 15:
                errors.append(f"{rel(p)}: quotation of {words} words (max 14)")
        for ref in set(E_REF.findall(text)) - eids:
            errors.append(f"{rel(p)}: cites unknown {ref}")
        if not re.search(r"\(ch\.\s*\S", text):
            warnings.append(f"{rel(p)}: no chapter citations found")


def check_evidence_ref(eids: set[str], cards: dict[str, Path]) -> None:
    ref = SKILLS / "salesmaxxing" / "references" / "evidence.md"
    if not ref.exists():
        errors.append("skills/salesmaxxing/references/evidence.md is missing")
        return
    text = ref.read_text(encoding="utf-8")
    for e in sorted(eids):
        if f"| {e} |" not in text:
            errors.append(f"{rel(ref)}: ledger entry {e} missing from the skill's evidence reference")
    for c in sorted(cards):
        if f"| {c} |" not in text:
            errors.append(f"{rel(ref)}: book card {c} missing from the skill's evidence reference")


def check_skills(eids: set[str], cards: dict[str, Path]) -> None:
    for p in sorted(SKILLS.rglob("*.md")):
        in_code = False
        in_dont_use = False
        for n, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            if line.startswith("## "):
                in_dont_use = line.strip() == "## Numbers we don't use"
            if in_dont_use:
                continue
            if line.strip().startswith("```"):
                in_code = not in_code
                continue
            if in_code:
                continue
            for ref in E_REF.findall(line):
                if ref not in eids:
                    errors.append(f"{rel(p)}:{n}: unknown {ref}")
            for ref in B_REF.findall(line):
                if ref not in cards:
                    warnings.append(f"{rel(p)}:{n}: book card {ref} not written yet")
            if NEEDS_CITE.search(line) and not (E_REF.search(line) or B_REF.search(line)):
                errors.append(f"{rel(p)}:{n}: claim needs a citation: {line.strip()[:80]}")


def main() -> int:
    eids = ledger_ids()
    cards = card_ids()
    check_forbidden()
    check_cards(cards, eids)
    check_skills(eids, cards)
    check_evidence_ref(eids, cards)
    for w in warnings:
        print(f"warn  {w}")
    for e in errors:
        print(f"ERROR {e}")
    print(f"\n{len(eids)} ledger entries · {len(cards)} book cards · {len(errors)} errors · {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
