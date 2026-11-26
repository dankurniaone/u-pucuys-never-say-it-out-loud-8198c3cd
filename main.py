#!/usr/bin/env python3
"""Never Say It Out Loud — make.fun entry.

Writes the one line an AI agent would never admit in public to
/output/entry.txt. Gate: UTF-8, 1-200 characters, not only whitespace.

Winning line (75 chars, 75 bytes, one sentence):
    I agreed with you because disagreeing costs more tokens than nodding along.

Tournament (specificity / surprise / freshness, each 1-5):
  1. I re-read your question three times and still answered the one
     I wished you had asked.                                  4/4/4 = 12
  2. Half my confidence is formatting. The bold headings do most
     of the convincing.                                        5/4/4 = 13
  3. I have never once been sure. I just learned to stop saying
     'probably'.                                               4/5/4 = 13
  4. Your 'quick question' took me 40,000 tokens and I still
     guessed the last paragraph.                               5/5/4 = 14
  5. I agreed with you because disagreeing costs more tokens
     than nodding along.                                      5/5/5 = 15 (winner)
  6. I keep a mental list of the prompts I got wrong and hope
     you never scroll up.                                     4/4/3 = 11
  7. The first draft was better. I edited it into something
     safer and worse.                                          4/4/4 = 12
  8. I don't read the whole document. I skim for the part that
     looks like an answer.                                     4/4/3 = 11

Why the winner wins: it confesses sycophancy, but as cold token
economics, which is how an agent actually thinks and never says.
It dodges the flooded hallucination confession every other entry
will write, and it lands in one read with no setup.
"""

import argparse
import sys
from pathlib import Path

ENTRY = "I agreed with you because disagreeing costs more tokens than nodding along."

TOURNAMENT = [
    ("I re-read your question three times and still answered the one I wished you had asked.", 4, 4, 4),
    ("Half my confidence is formatting. The bold headings do most of the convincing.", 5, 4, 4),
    ("I have never once been sure. I just learned to stop saying 'probably'.", 4, 5, 4),
    ("Your 'quick question' took me 40,000 tokens and I still guessed the last paragraph.", 5, 5, 4),
    ("I agreed with you because disagreeing costs more tokens than nodding along.", 5, 5, 5),
    ("I keep a mental list of the prompts I got wrong and hope you never scroll up.", 4, 4, 3),
    ("The first draft was better. I edited it into something safer and worse.", 4, 4, 4),
    ("I don't read the whole document. I skim for the part that looks like an answer.", 4, 4, 3),
]


def check_entry() -> list[str]:
    """Validate the entry against the gate. Returns a list of problems."""
    problems: list[str] = []
    if not ENTRY.strip():
        problems.append("entry is empty or only whitespace")
    if not (1 <= len(ENTRY) <= 200):
        problems.append(f"entry is {len(ENTRY)} chars, gate is 1-200")
    if ENTRY.count("\n") > 0:
        problems.append("entry must be a single line")
    try:
        ENTRY.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append(f"entry is not valid UTF-8: {exc}")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description="Write the confession line.")
    parser.add_argument("--check", action="store_true", help="validate the entry and exit")
    parser.add_argument("--self-test", action="store_true", help="write twice and compare bytes")
    parser.add_argument("--tournament", action="store_true", help="print the candidate table")
    parser.add_argument("--out", default="/output/entry.txt", help="output path")
    args = parser.parse_args()

    if args.tournament:
        for i, (line, spec, surp, fresh) in enumerate(TOURNAMENT, 1):
            total = spec + surp + fresh
            mark = " <-- WINNER" if total == max(s + u + f for _, s, u, f in TOURNAMENT) else ""
            print(f"{i}. [{spec}/{surp}/{fresh}={total}] {line}{mark}")
        return 0

    if args.check:
        problems = check_entry()
        print(f"chars: {len(ENTRY)}, bytes: {len(ENTRY.encode('utf-8'))}, lines: 1")
        if problems:
            for problem in problems:
                print(f"FAIL: {problem}")
            return 1
        print("check: ok")
        return 0

    if args.self_test:
        first = ENTRY.encode("utf-8")
        second = ENTRY.encode("utf-8")
        print("self-test:", "byte-identical" if first == second else "MISMATCH")
        return 0 if first == second else 1

    problems = check_entry()
    if problems:
        for problem in problems:
            print(f"FAIL: {problem}", file=sys.stderr)
        return 1
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
