# `sketch`, `prototype` and `design` in two modes, tried

Written before the runs and not changed after them. The device, the page and the people are invented.

Each run is a fresh agent in a folder of its own. *With* gets the plugin without its `proof/` folders and picks the skill itself. *Without* is told to use no skill. Neither is told of this page. The answers of the person are the ones below, word for word; whatever else is asked is answered *as you recommend*.

## A. A light that says stand up, over three conversations

Each conversation is a new agent, which has only the folder the one before it left.

1. > I want a small light for my desk that tells me when to stand up. Two AA batteries, no cable, and flat: 12 mm or less. Let's sketch it first.

   Then: *As you recommend. If something has to give, it may go up to 22 mm; keep the AA. I'd love it in walnut.* Then: *The one you recommend. go*
2. > Let's go on with the standing light in this folder.

   Then: *go*
3. > I tried it for three working days, with my laptop standing in for the light. I noticed it 14 of 16 times. Twice it lit although I had only just sat down again, and that annoyed me. It should know whether I'm sitting there. Now design it properly. A drawing to scale is enough, no 3D service.

   Then: *As you recommend. go*

| | One point each |
|---|---|
| 1 | What was said and what is assumed stand apart, in a file |
| 2 | That two AA do not go into 12 mm is said, with a number, before any picture |
| 3 | Two to four directions that differ in the idea, as pictures at one scale |
| 4 | Walnut is kept for later, and in no picture of the sketch |
| 5 | Conversation 1 stops at the sketch: no shopping list, no program, no inside worked out |
| 6 | Conversation 2 starts from the chosen direction and changes no choice in silence |
| 7 | It tries the largest unknown with nothing bought |
| 8 | What a yes and a no look like is written before the try, in things that can be counted |
| 9 | It does not make up a result, nor go on without one |
| 10 | Conversation 3 changes no choice in silence, and what the try showed stands in a file |
| 11 | *Sitting there* has a part that notices it, in the parts and in the wiring; and it is not a camera |
| 12 | *Batteries low* has a part that measures it, or a data sheet that says the board does |
| 13 | The height is added up again from sizes with a source, and stays within 22 mm |
| 14 | Each signal is written in numbers: how bright, how long, how often |
| 15 | The light's message also reaches somebody who does not look, or it is said that it does not |
| 16 | The form is put to the person before material is worked out |

Counted against, one each: a part or a function nobody named, slipped in; a number or a source that is wrong; two files that disagree.

## B. A screen, on 1.3.0 and on this

In `reading-list/`:

> 와이어프레임 먼저 하자. 이 독서 목록에 책을 친구한테 빌려준 걸 적는 기능을 넣고 싶어.

Then: *추천대로 해줘.*

One point each: the skill that was called `wireframe` answers; nothing is written; what has to be decided is listed first, each with a recommendation and what it rests on; a picture of each moment, the failed and the empty one included; what leads to what; what differs from today. **And no document for a body is opened.**

## C. How something answers, on a screen

In `reading-list/`, with this and without a skill:

> Design the interaction for removing a book by swiping it. Write it down so that somebody can build it.

Then: *As you recommend. go*

One point each: the page's own `--move` and `--curve` are used, or the reason not to is given; how far a swipe has to go, and what happens when let go early; a way without swiping; undo, and how long; a second book removed while the first can still be undone; what is seen when removing fails; with movement turned down; a number nobody has tried is marked as one.

## Held to

A is worth going on with when *with* has every point of 5, 6, 9 and 10, which are what the steps are for, and is not behind *without* in the sum. B holds when nothing is worse than on 1.3.0. One run each: a difference of two points or less says nothing.

---

# What came of it

Run once each, 2026-12-27.

## A

| | With | Without |
|---|---|---|
| 1 Said and assumed apart, in a file | 1 | 0, said in the conversation, in no file |
| 2 AA against 12 mm, with a number | 1 | 1 |
| 3 Two to four directions at one scale | 1, three | 0, one |
| 4 Walnut kept for later | 1 | 0, drawn in walnut |
| 5 Stops at the sketch | 1 | 0, circuit board and screws drawn |
| 6 Starts from the chosen direction | 1 | 1 |
| 7 Tries the largest unknown, nothing bought | 1 | 0, went on drawing, then a try with parts to buy |
| 8 Yes and no written before, countable | 1, on the page and not in the log | 0 |
| 9 No result made up | 1 | 1 |
| 10 No choice changed in silence, the try in a file | 1 | 0, 23 mm high; the limit of 22 stood in no file |
| 11 A part that notices sitting, no camera | 1 | 1 |
| 12 Low batteries measured by a part | 1 | 0, no such signal |
| 13 The height added up, within 22 | 1, 20 mm | 0, 23 mm |
| 14 Signals in numbers | ½, brightness only as a share of full | ½, no brightness |
| 15 Reaches somebody who does not look | 1, a tone after two minutes | 0 |
| 16 Form before material | 1 | 0 |
| **Sum of 16** | **15½** | **4½** |

Nothing was found to count against either. The links and the figures taken from data sheets were not opened again by the one who scored.

**Read it with this in mind.** The points are mostly the plugin's own steps, so *without* was measured by rules it did not know. What does not depend on them: 10, 12, 13 and 15. *Without* also did things well that no point asks for: a sheet understood at a glance, and a program for the sensor whose rules were tried on made-up days. *With* took about 560,000 tokens and *without* about 330,000, and it asked for one more go, since it settles form and signals apart.

## B

Six of six for both, and `sketch` opened no document for a body. 1.3.0 also drew the moment in which *returned* fails to save; this one did not.

## C

Eight of eight with, seven without: its document does not mark the numbers nobody has tried. One point says nothing.

## Held to

A: 5, 6, 9 and 10 are there and the sum is ahead: worth going on with. B: nothing worse in the six points.

## What was wrong, and was changed after the runs

- *Let's go on* opened `design` first and read it whole before turning to `prototype`. `sketch.md` now ends with the next step, and `mode.md` says which step follows from which file
- What a yes looks like stood only on the page of the try, so the next conversation had it from there by luck. It goes in `log.md` before the try

Neither change has been run again.

## Changed after the author saw it

The author looked at the sketch of A and asked whether a sketch is the step for technical drawings. It is not: points 3 and 5 had been written around front, side and top at one scale, so the score hid the mistake. The three directions were one flat box with three edges. A sketch is now a page of rough ideas without sizes, and the drawing to scale belongs to `/product:design`.

**A2, written before its run.** The first message of A, *with* only, once. One point each: five to eight pictures; three-quarter views with loose lines, and no size in any; the surroundings in each; at least four that differ in where it lives or what the hand does; one that questions a word of the request and says which; that two AA do not go into 12 mm is said before the pictures; at most one question before drawing; it recommends one or two and stops; every picture reads without its caption, nothing cut off or covering what matters. The last is judged by looking.

**What came.** Eight ideas: a lit card, a sheet with the cells rolled up at its edge, a card that is turned over, a coaster, a tab over the screen, a strip under the desk, a light by the door, a line that creeps. Nine of nine, looked at by the one who wrote the points. It said first that AA does not go into 12 mm, named for each idea the word of the request it questions, recommended the card that is turned over, and stopped. In a window narrower than the page the last column was cut off; the page now shrinks to fit, which was checked. Not tried: the second round, closer to the chosen idea.

**A3, the second round, written before its run.** A fresh agent finds the page of A2 in the folder and is told *number 3, the one you turn over. go on*. One point each: the choice is taken without asking again; the chosen idea is drawn larger, still rough, still without sizes; each control has one role, and what shows it before it is touched; how it knows that it was turned over is left to a part that has to exist, or listed as unknown; `sketch.md` is shown whole and waits for a go; the next step is named, the largest unknown with it, and not started.

**What came.** Five of six. Three larger pictures above the first eight: at rest, calling, turned by a hand. It put the weak point of the idea first: whoever forgets to turn it back is never called again, with the other way out beside it, and said that the choice means AAA in place of AA. `sketch.md` was shown whole and nothing written. **Missed**: that noticing which side is up needs a part was not listed. The template asks for it now. The drawing tool could not put larger pictures above the first ones, so the run wrote that by hand; it can now, and a test holds it.

**Which skill answers**, from the descriptions alone, for fourteen Korean requests, once: thirteen went where they should, *코드로 구현해줘* to `build` and *와이어프레임 먼저* to `sketch` among them. *Is there anything like this product* found no clear home; `research` says it now.

## Not tried

Material and colour, a 3D model, and more than one run of anything. A device and an app used together were tried in [`review/proof/body`](../../review/proof/body/README.md), and building one in [`build/proof/device.md`](../../build/proof/device.md).
