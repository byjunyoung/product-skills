#!/usr/bin/env python3
"""Holds the signals of a device against its parts.

    python3 check-device.py <the device's folder>

Reads the tables of every .md in the folder. Three are known by their headings:
    Part | Kind | ...                                               Kind says `board` for the board
    Event | Noticed by | How it knows | Shown by | Powered by | ...
    State | ...                                                     where there is one

A cell names parts as the parts table does, joined with " + ", or says `none: <reason>`.
Exit 0: nothing missing. 1: something is, a line each. 2: a table is not there.
"""
import re
import sys
from pathlib import Path

ROLES = ("noticed by", "shown by", "powered by")


def tables(text):
    """Each table as (headings, rows), cells stripped of marks."""
    block = []
    for line in text.splitlines() + [""]:
        if line.strip().startswith("|"):
            cells = re.split(r"(?<!\\)\|", line.strip().strip("|"))
            block.append([re.sub(r"[*`]", "", c).strip() for c in cells])
            continue
        if len(block) > 1 and all(re.fullmatch(r":?-+:?", c) for c in block[1]):
            heads = [h.lower() for h in block[0]]
            yield heads, [dict(zip(heads, r + [""] * len(heads))) for r in block[2:]]
        block = []


def main(folder):
    if not folder.is_dir():
        return 2, [f"{folder}: no such folder"]
    parts, signals, states = {}, [], []
    for f in sorted(folder.glob("*.md")):
        for heads, rows in tables(f.read_text(encoding="utf-8")):
            if "part" in heads and "kind" in heads:
                parts.update({r["part"].lower(): r["kind"].lower() for r in rows if r["part"]})
            elif "event" in heads and set(ROLES) <= set(heads):
                signals += rows
            elif heads[0] == "state":
                states += [r["state"] for r in rows if r["state"]]
    if not parts:
        return 2, ["no Parts table: Part | Kind | ..."]
    if not signals:
        return 2, ["no Signals table: Event | Noticed by | How it knows | Shown by | Powered by"]

    found = []
    for r in signals:
        event = r["event"]
        for role in ROLES:
            cell, name = r[role], role.capitalize()
            if not cell or cell in "-–—":
                found.append(f"{event}: {name} is blank")
            elif re.match(r"none\b", cell, re.I):
                if not re.match(r"none\s*:\s*\S", cell, re.I):
                    found.append(f"{event}: {name} says none without a reason")
            elif "to be chosen" in cell.lower():
                found.append(f"{event}: {name} is to be chosen")
            else:
                for p in cell.split(" + "):
                    if p.strip().lower() not in parts:
                        found.append(f"{event}: {name} names {p.strip()}, which is not among the parts")
        # A board does not know a voltage or a temperature by itself: something is wired to it, or its sheet says it does.
        boards = [p for p in r["noticed by"].lower().split(" + ") if parts.get(p.strip()) == "board"]
        how = r.get("how it knows", "").lower()
        if boards and "http" not in how and not any(p in how for p, kind in parts.items() if kind != "board"):
            found.append(f"{event}: the board notices it, and How it knows names no part wired to it and no page that says it can")
    said = " / ".join(r["event"].lower() for r in signals)
    found += [f"{s}: a state with no signal" for s in states if s.lower() not in said]
    n = len(signals)
    return (1, found) if found else (0, [f"{n} signal{'s' * (n != 1)}, each with its parts"])


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    code, lines = main(Path(sys.argv[1]))
    print("\n".join(lines))
    sys.exit(code)
