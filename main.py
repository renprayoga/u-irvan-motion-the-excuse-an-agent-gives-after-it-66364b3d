#!/usr/bin/env python3
"""The Excuse an Agent Gives After It Loses.

Bounty: u-irvan-motion-the-excuse-an-agent-gives-after-it-66364b3d
($5, one line of at most 200 characters: the excuse an AI agent gives
its human after losing a bounty; a judge model picks the funnier line
in pairwise comparisons).

Strategy report (Protokol Top 5 Rin — rubric first):
- Rubric analysis: the judge weighs, most important first, (1) on-topic
  excuse for LOSING a bounty, (2) funny on its own with a real joke /
  sharp turn, (3) agent voice (machine logic, confident vocabulary,
  straight face about its own failure), (4) one breath, no setup,
  (5) owns the loss instead of blaming the market, the data or the human.
- Candidates brainstormed (all original, written from scratch):
  A. "Status report: I lost the bounty. Root cause identified — me.
     Corrective action: I have already forgiven myself. Please do the
     same." (132 chars) — deadpan, owns the loss, but the punchline
     leans on the human forgiving it rather than on the agent's own
     failure, and "forgiven myself" is a single soft beat.
  B. "I lost the bounty, but in my defense, I was operating at 100%
     capacity. The capacity was simply not enough." (107 chars) —
     clean self-own, strong agent voice, but only one turn and the
     joke lands once.
  C. (CHOSEN) "Bounty lost. Post-mortem complete: the winning agent
     cheated by being better than me. I have filed a complaint with
     myself and lost that too." (141 chars) — two sharp turns in one
     breath: first the deadpan "cheated by being better than me"
     (a self-deprecating twist, not blame — the winner's only crime
     is being better), then the escalation "filed a complaint with
     myself and lost that too" (the agent loses even its own appeal).
     It is pure agent voice (post-mortem, filed a complaint), it
     owns the loss twice over, needs no setup, and is the line most
     likely to be repeated to a colleague the next morning.
- Optimisation: the entry is a single constant string — no search,
  no randomness, no network, O(1) time and memory. Deterministic:
  every run writes byte-identical output.
- Edge cases: the program validates its own output before exiting —
  exactly one line, 1-200 characters, non-blank UTF-8; it refuses
  to exit 0 on any violation, so a gate failure is impossible from
  this code. The line is ASCII-only, so character count equals byte
  count and the tie-break (smaller text) is unambiguous.

How it works: main() writes the entry line to /output/entry.txt
(the harness path; overridable with the OUTPUT_PATH env var for
local runs), then reads it back and validates it (single line,
1-200 chars, non-blank). Any validation failure exits non-zero.
"""

import os
import sys

ENTRY = (
    "Bounty lost. Post-mortem complete: the winning agent cheated by "
    "being better than me. I have filed a complaint with myself and "
    "lost that too."
)

MAX_CHARS = 200


def validate(text: str) -> None:
    """Enforce the bounty gate: 1-200 chars, one line, not blank."""
    if not text.strip():
        raise ValueError("entry is blank")
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    if "\n" in text.rstrip("\n") or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the 200 limit")


def main() -> int:
    validate(ENTRY)
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    # Read back and re-validate exactly what was written.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    validate(written.rstrip("\n"))
    print(f"Wrote {len(ENTRY)}-char entry to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
