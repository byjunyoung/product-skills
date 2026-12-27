# Sketch a body

For `physical` and `both`. Takes the place of *Today's screen*, *The shape* and *Drawing in text*. What a recommendation rests on stays. Load the criteria with `--only-physical`. **Unlike a screen's, this sketch is written down**, on a go, since weeks may lie before the next step.

**A sketch is for having ideas, not for measuring one.** Many, rough, quickly, and each a different thought. Settles the idea and the role of each control. Not here: sizes, front-side-top drawings, sections, parts, how strong a light, material. Those are `/product:design`.

## 1. Before drawing

- Two lists: said, assumed. **At most one question**, and only when its answer would change every sketch. The rest is assumed and said
- **What cannot be**, in a line, before any picture: the one thing inside that is larger than what was wished, by how much, and what could give. A sum of all parts waits for the form
- What people use for this today, and a few real things near it, for ideas. One line each, with links

## 2. Many rough ideas

**Five to eight on one page**, `sketch.html`, each drawn as a hand would: a three-quarter view with loose lines, the light or the movement in one colour, and **the place it lives in around it**, a desk, a wall, a hand, a cup. Under it a name and one line on what a person does with it. No sizes and no numbered parts.

**They differ in the thought**: where it lives, what the hand does, what tells, what it borrows from a thing people know. Two that are the same box with another edge are one idea. At least one keeps to the words of the request, and at least one questions them, and says which word.

[`rough.py`](../../_common/scripts/lib/rough.py) draws such lines; its head says how. Look at the page before showing it: does each read without its caption, does nothing cover what matters, is nothing cut off.

Say which one or two you would go on with and why. The person picks, mixes, or sends them back. A wish about colour or material is kept for later, in no picture.

## 3. Closer to the chosen one

The one or two that were picked, larger, two or three sketches each: at rest, at the moment that matters, in use with the hand. Still rough. Here **each control gets one role**, taken from a device people know, which is named: what it does, what shows that before it is touched, what happens when it is pressed by mistake. A second role is a control more: ask whether it can go to the app, or go. What the person asked for stands above this rule; say what somebody would run into.

They go on the same page, above the first ones, which stay (`part` in `rough.py`).

**Play the idea through once, a whole day of it**: started, answered, put back, forgotten, turned on again. Where the picture never said what happens, that is a choice: show it beside the go, with your recommendation and what it costs. If the idea breaks a limit that was given, say which one gives way.

## 4. Write

The page of pictures is how ideas are shown, and needs no go. `sketch.md` does: show it whole and ask.

```
# {device}: sketch
Mode · date
## Said          ## Assumed
## Limits        what was given and what may give: sizes, power, place
## Ideas         name │ the thought │ good at │ gives up │ chosen, or why not
## Controls      control │ role │ known from │ shown by │ pressed by mistake
## References    product │ what is taken │ link
## For later     wishes about material and colour, in the person's words
## Unknown       what could stop this, the largest first; what it has to notice by itself (turned, lifted, somebody there), since that needs a part
## Next          the skill that takes the largest unknown: /product:prototype
```

**End** with the choice, what is assumed, and the largest unknown: `/product:prototype` tries it, with nothing bought.
