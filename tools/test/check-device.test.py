#!/usr/bin/env python3
"""check-device.py: a signal whose sensor, light or supply is not among the parts is found.

    python3 tools/test/check-device.test.py
"""
import subprocess, sys, tempfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[2] / "plugins/product/_common/scripts/check-device.py"
PARTS = """## Parts
| Part | Kind | Price |
|---|---|---|
| Nano board | board | 5 |
| Reed switch | sensor | 1 |
| Divider, 2 x 100k | sensor | 1 |
| Amber LED | light | 1 |
| Two AA cells | power | 2 |
"""
HEAD = "## Signals\n| Event | Noticed by | How it knows | Shown by | Powered by |\n|---|---|---|---|---|\n"
GOOD = HEAD + "| Lid open | Reed switch | Pin D2 | Amber LED | Two AA cells |\n"
failed = []


def run(label, files, code, *says):
    with tempfile.TemporaryDirectory() as d:
        for n, t in files.items():
            (Path(d) / n).write_text(t, encoding="utf-8")
        r = subprocess.run([sys.executable, str(SCRIPT), d], capture_output=True, text=True)
    out = r.stdout + r.stderr
    ok = r.returncode == code and all(s in out for s in says) and "Traceback" not in out
    print(("PASS  " if ok else "FAIL  ") + label + ("" if ok else f"  — {r.returncode}: {out}"))
    if not ok:
        failed.append(label)


row = lambda r: HEAD + r + "\n"
run("everything is there, across two files", {"build-plan.md": PARTS, "interaction.md": GOOD}, 0, "1 signal")
run("a blank cell", {"a.md": PARTS + row("| Battery low |  | | Amber LED | Two AA cells |")}, 1, "Battery low", "Noticed by")
run("a part that is not listed", {"a.md": PARTS + row("| Too hot | Thermistor | Pin A1 | Amber LED | Two AA cells |")}, 1, "Too hot", "Thermistor")
run("the board measures, with nothing between", {"a.md": PARTS + row("| Battery low | Nano board | It measures the voltage | Amber LED | Two AA cells |")}, 1, "Battery low", "How it knows")
run("the board measures through a listed part", {"a.md": PARTS + row("| Battery low | Nano board | Divider, 2 x 100k on A0 | Amber LED | Two AA cells |")}, 0)
run("the board can do it by itself, with the page that says so", {"a.md": PARTS + row("| No connection | Nano board | No reply, https://example.com/sheet | Amber LED | Two AA cells |")}, 0)
run("two parts in a cell, one of them missing", {"a.md": PARTS + row("| Lid open | Reed switch | D2 | Amber LED + Buzzer | Two AA cells |")}, 1, "Buzzer")
run("to be chosen is said, not hidden", {"a.md": PARTS + row("| Lid open | to be chosen | D2 | Amber LED | Two AA cells |")}, 1, "to be chosen")
run("none needs its reason", {"a.md": PARTS + row("| Dead cells | none | - | none | none |")}, 1, "reason")
run("none with a reason passes", {"a.md": PARTS + row("| Dead cells | none: nothing is left to notice it | none: same | none: same | none: same |")}, 0)
run("a state without a signal", {"a.md": PARTS + GOOD + "\n## States\n| State | Way out |\n|---|---|\n| Charging | unplug |\n"}, 1, "Charging")
run("a state that a signal names", {"a.md": PARTS + GOOD + "\n| State | Way out |\n|---|---|\n| Lid open | close it |\n"}, 0)
run("no signals table", {"a.md": PARTS}, 2, "Signals")
run("no parts table", {"a.md": GOOD}, 2, "Parts")
run("an empty folder", {}, 2)
print(f"\n{'PASS' if not failed else 'FAIL'}")
sys.exit(bool(failed))
