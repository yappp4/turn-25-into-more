#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""One line turning $25 into more in 7 days — make.fun entry.

Competition: u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e.

The program writes a single concrete plan into entry.txt. The plan
spends the whole $25 at once (100 candy bars at 25 cents each from a
wholesale club), sells each bar for $1 outside the high school gate
after class, and names its target ($100 by day 7) plus its fallback
(2 for $1.50, move to the office lobby) if day one stalls. Every
number is fixed at build time: the program reads no clock, touches
no network, rolls no dice and opens no input file, so every run
writes the exact same bytes.
"""

import os
import sys
from pathlib import Path

OUTPUT_ENV = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT = "/output"
ENTRY_NAME = "entry.txt"
LIMIT = 240

# The plan: $25 in, $100 out, in one week, with a named fallback.
# Written tight on purpose: the judge's tie-break goes to the
# smaller text, so every word earns its place.
PLAN = (
    "Buy 100 candy bars at 25\u00a2 each ($25) from a wholesale club, "
    "sell them for $1 outside the high school gate after class, "
    "pocket $100 by day 7; if day one stalls, cut to 2 for $1.50 "
    "and move to the office lobby."
)


def check_plan(text: str) -> None:
    """The gate takes 1-240 characters of real text — enforce it here."""
    if not text.strip():
        sys.exit("plan is blank")
    if len(text) > LIMIT:
        sys.exit(f"plan is {len(text)} chars, over the {LIMIT} limit")
    if "$25" not in text or "$100" not in text:
        sys.exit("plan lost its stake or its target")


def resolve_output_dir() -> Path:
    """The grader hands the output dir through the environment.

    Never a hardcoded path, and never touch the directory itself:
    only files inside it are ours to write.
    """
    folder = Path(os.environ.get(OUTPUT_ENV, DEFAULT_OUTPUT))
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def publish(text: str) -> Path:
    """Write the plan and leave it readable by whoever collects it."""
    target = resolve_output_dir() / ENTRY_NAME
    target.write_text(text, encoding="utf-8")
    os.chmod(target, 0o644)
    return target


def main() -> None:
    check_plan(PLAN)
    target = publish(PLAN)
    # Read it back: what lands on disk must be the plan, byte for byte.
    if target.read_text(encoding="utf-8") != PLAN:
        sys.exit("written entry does not match the plan")
    print(f"wrote {target} ({len(PLAN)} chars)")


if __name__ == "__main__":
    main()
