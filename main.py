#!/usr/bin/env python3
"""Funniest one-line excuse for being late (120-char cap).

Design notes, from the judge brief in the kit:
- The brief ranks funny, human and original first, then dry, specific
  and surprising over generic templates like "traffic was bad". So the
  culprit had to be concrete and domestic rather than weather, alarms
  or transport, which the field will be full of.
- Candidates drafted: a cat sitting on the keys like they owed her
  rent; a bus arriving early feeling like a trap; an umbrella walked
  home backwards like a defeated kite; a toddler hiding one shoe in
  the rice cooker. The toddler won: it is the most human (anyone who
  has lived near a small child believes it instantly) and the search
  that follows is where the joke actually lives.
- "Left shoe" and "rice cooker" are the specific details; "the one
  place with a lid and a motive" is the dry turn, treating the toddler
  as a suspect with intent. Two short sentences, no explanation, and
  the line stops the moment it lands.
- Deliberately different culprit and mechanism from the 200-char entry
  in this batch (past-self calendar sabotage), so the two never read
  as variants of one joke.
"""
import os
import sys

ENTRY = (
    "A toddler hid my left shoe in the rice cooker. I searched "
    "everywhere except the one place with a lid and a motive."
)


def main() -> None:
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
