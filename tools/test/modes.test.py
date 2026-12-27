#!/usr/bin/env python3
"""What the documents promise about the two modes and about a body, checked where a machine can.
The rest is judged, and is proved by the runs under proof/.

    python3 tools/test/modes.test.py
"""
import re

from skill_docs import P, Skill

read = lambda p: (P / p).read_text(encoding="utf-8")
mode, over = read("_common/mode.md"), read("_common/hand-over-device.md")
sk, pr, de = Skill("sketch"), Skill("prototype"), Skill("design")
c = de.check
body = {k.name: k.docs.get("device.md", "") for k in (sk, pr, de)}
c("the first three have a document for a body", all(body.values()))
c("a screen is told to go on without opening it", all("a screen, go on. Otherwise read `${CLAUDE_PLUGIN_ROOT}/_common/mode.md`" in k.text for k in (sk, pr, de)))
c("nothing that speaks of a body is digital", "Nothing that speaks of a body: `digital`" in mode)
c("the mode is said and not asked", "Never ask about it by itself" in mode)
c("the setting ships at auto", de.block("meta.mode") == "auto" and "`meta.mode`" in mode)
c("one step at a time, and the next is not started", "Never start it" in mode)
c("what was chosen stays chosen", "What was chosen stays chosen" in mode)
c("each document for a body is short", all(t.count("\n") < 80 for t in (*body.values(), mode)))
c("each file of a device has one writer", all(f"| `{f}`" in mode for f in ("sketch.md", "form.md", "interaction.md", "log.md")))
c("weapons are out", "A weapon" in mode)
c("the rough sum comes before the pictures", -1 < body["sketch"].find("before any picture") < body["sketch"].find("## 3."))
c("a sketch is many rough ideas in their place, without sizes", all(x in body["sketch"] for x in ("Five to eight", "the place it lives in", "No sizes", "rough.py")))
c("the drawing to scale belongs to the form", "at one scale" in body["design"] and "at one scale" not in body["sketch"])
c("the first try buys nothing, and is written down before", "With nothing bought" in body["prototype"] and "Before the try" in body["prototype"])
c("form, then interaction, then material", -1 < body["design"].find("## 1. Form") < body["design"].find("## 2. Interaction") < body["design"].find("## 3. Material"))
c("the sum comes before the 3D", -1 < body["design"].find("before any 3D") < body["design"].find("in 3D**, by"))
heads = ["Event", "Noticed by", "How it knows", "Shown by", "Powered by"]
inter, script = de.docs.get("interaction.md", ""), read("_common/scripts/check-device.py").lower()
c("the headings are those the script knows", "| " + " | ".join(heads) + " |" in inter and "| Part | Kind |" in body["design"] and all(h.lower() in script for h in heads))
c("the check is run, and again at the end", "check-device.py" in body["design"] and "check-device.py" in over)
c("a gesture has a button that does the same", "the button that does the same" in inter)
m = de.docs.get("model.md", "")
c("where the model is kept is said before the first", "Before the first 3D Builds model" in m)
c("every maker of the setting has a row", all(f"| `{x}` |" in m for x in ("3d-builds", "cad", "drawing")))
c("the page for a body reports what disagreed", "What disagreed is the result" in pr.docs.get("body.md", ""))
rest = {n: Skill(n) for n in ("research", "build", "review", "qa")}
later = {n: k.docs.get("device.md", "") for n, k in rest.items()}
c("the later ones have a document for a body, a short one", all(0 < t.count("\n") < 80 for t in later.values()))
c("they are told of the mode, and a screen goes on", all("a screen, go on. Otherwise read `${CLAUDE_PLUGIN_ROOT}/_common/mode.md`" in rest[n].text for n in ("research", "build", "qa")) and "_common/mode.md" in rest["review"].text)
c("the person decides the money", "Nothing is ordered here" in later["build"])
c("a level says what a yes is before it is built", "before it is built, *yes looks like*" in later["build"])
c("the assembly is written from the parts that came", "from the parts that came" in later["build"])
c("the parts table is the one the script reads", "Part │ Kind │" in later["build"] and "check-device.py" in later["build"])
c("the review runs the check, and adds up again", "check-device.py" in later["review"] and "[does not add up]" in later["review"])
c("each tag of the body has a grade", all(g in ("blocking", "warning") for g in re.findall(r"^\| `\[[^|]*\| .* \| (\w+) \|$", later["review"], re.M)) and later["review"].count("| blocking |") >= 4)
c("the person's hands run it, untold", "without saying first what should have happened" in later["qa"])
c("what exists is looked up and not remembered", "from a page that was opened" in later["research"])
de.name = "modes of"
de.done()
