# One set of skills, two modes: digital and physical

Status: agreed by the author on 2026-12-27. All six steps are built and tried once each (`skills/sketch/proof/`, `skills/review/proof/body/`, `skills/build/proof/device.md`). Not tried: `qa`, `research` and `task` on a body, material, and a 3D model.

Lines marked **(decided)** are the author's own choices from the 2026-12-27 conversation. Lines
marked **(call)** were made by the drafting agent, and are listed again at the end.

This replaces the shape of the physical design of 2026-12-26, which was three skills of their own,
then one. That design, its skill and its runs are on a local branch and were never published. What
is taken from it is under *What is taken over*.

## Intent

The author does not take *product* to mean a digital one, and often makes a body with a screen. The
plugin has skills for the screens and none for the body. The author also wants the way a physical
product is designed to be visible in the skills, and not only a device to come out at the end.

## Goals

1. **(decided)** Physical products are handled by the skills that exist, not by new ones.
2. **(decided)** A mode says which kind of product it is.
3. **(decided)** The process of designing a physical product is in the skills, step by step.
4. **(decided)** `wireframe` becomes `sketch`, and `code` becomes `build`.
5. **(decided)** Interaction is designed in `design`, in both modes.
6. Digital work is no worse than in 1.3.0.

## Non-goals

- Production: tooling, certification, factory files, the validation builds before it. The end is one
  that works
- Circuit board layout. Prototypes are made of modules and development boards
- Ordering. The skill writes the list; the person buys
- Weapons, their parts, and replicas of them

## Anti-goals

- A question about the mode at every start
- The whole process done in one go, with nobody choosing on the way
- A part nobody asked for, kept because an earlier draft had it
- A digital project that has to read about batteries

## The mode

`digital`, `physical` or `both`. It belongs to the **product**, not to a skill, so that `design`
cannot be in one and `review` in the other.

Found in this order, and the first that answers wins:

| | |
|---|---|
| 1 | What the person says now: "design this as a physical one". For this run only |
| 2 | The spec: one line near its top, `Mode: physical`. `prd` writes it |
| 3 | The setting `meta.mode`, for a project without a spec. Ships as `auto` |
| 4 | `auto`: worked out from the request and the files |

- The skill says the mode in one line at the start, and where it came from. It asks only when the
  request fits both and the answer changes what is made **(call)**
- Nothing found that speaks of a body: `digital`. So every project of today goes on as it does
- `both`: each entry of the spec says who answers it, the screen, the body, or both and what each does

**How a skill reads it.** `SKILL.md` keeps what holds in both modes. What only holds for a body is
in `device.md` beside it, read in `physical` and `both`. In `digital` it is not opened.

## The names

| Now | From 2.0.0 | Why |
|---|---|---|
| `wireframe` | `sketch` | It agrees a direction roughly, before anything is drawn. A wireframe is a word for screens; a sketch is a word for both |
| `code` | `build` | In a device, code is one part of what is built. `prototype` is made to answer a question, `build` to work |

The other ten keep their names.

The old commands stop working, so the version is **2.0.0**. The words people say stay as triggers:
"wireframe this", "와이어프레임 먼저", "implement this screen", "코드로 구현해줘". The changelog and
both root READMEs say what each old command is called now. The old names stand in 15 and 27 places,
in the skills, the shared documents, the READMEs and three tests. The changelog's past entries, the
records of past runs and older design documents are left as they were.

## What each skill does

| Skill | `digital` | `physical` adds or replaces |
|---|---|---|
| `research` | As now | Real products looked up, with their sizes; the device tried by people |
| `prd` | As now | Where it is used and by whom, size, budget, what must not change; what was said and what is assumed, in two lists |
| `task` | As now | A step of the build plan as a task, its answer as the done condition |
| `sketch` | As `wireframe` now, writing nothing | Five to eight rough ideas, drawn loosely where they live and without sizes, then the role of each control in the chosen one. **Leaves a file** |
| `design` | As now, **and interaction** | The chosen form in 3D, interaction, then material and colour |
| `prototype` | A page to press | The largest unknown, tried with nothing bought; in `both`, body and screen on one page |
| `build` | As `code` now | Parts to buy, assembly, the program in the device, a log |
| `review` | As now | Do the parts fit, does each signal have a part, do the body and the screen agree |
| `qa` | As now | The device that was built, against its done conditions |
| `whats-new` `slides` `worklog` | As now | Nothing |

### The process, as a person meets it

```
1  prd         what must hold        said and assumed are kept apart
2  research    what exists           real products, with sizes; what to take from each
3  sketch      which direction       rough ideas, the role of each control
4  prototype   the largest unknown   nothing bought; go on, change or stop
5  design      form and interaction  the chosen form in 3D, and every part fits
               material and colour   only when the form is settled
6  review      before money          parts, signals, body against screen
7  build       one that works        parts list, assembly, program, log
8  qa          does it hold          each done condition, tried on the device
```

- **One step at a time.** A step ends with the person choosing, and one line that names the next. No
  skill starts the next one by itself
- **Steps can be skipped or come again.** What a skipped step would have settled is listed as assumed
- **The files say where the work stopped**, so it can go on weeks later
- The order is shown in both READMEs, beside the one for screens

### Interaction, in `design`

Today `wireframe` settles what happens on which action, and `design` draws the states and the
arrows. Nothing settles how one state becomes the next, or a gesture. That gap is in the digital
half too. The line between the three:

| | Settles |
|---|---|
| `sketch` | What can be done, and what it leads to |
| `design` | How it answers, in detail |
| `prototype` | Whether it feels right |

In `design` it is a sixth kind of work, `interaction`, with a document for each mode.

| | `digital` | `physical` |
|---|---|---|
| Set off by | Tap, drag, key, time, an answer from the server | Press, hold, turn, lift, approach, time, the app |
| Answers with | Movement, change, sound, vibration of the phone | Light, sound, vibration, movement, a small screen |
| Written down | From, to, how long, which curve, what can break it off | Which part, how strong, how long, how often |
| Two at once | Which wins, and what becomes of the other | The same |
| Without one sense | With movement turned down, without sound | Without seeing, without hearing |

A number nobody has tried is marked `estimated`, and `prototype` is where it is tried.

## The files of a device

In a folder per device, under `physical.dir`; `null` asks once, offering the current folder.

| File | Written by | Holds |
|---|---|---|
| `sketch.md` | `sketch` | The directions, the chosen one, why the others lost, controls and their roles |
| `interaction.md` | `design` | Events, answers, states, which wins |
| `form.md` | `design` | Sizes and their sum, references, the model's link, finish |
| `log.md` | `prototype`, `build`, `qa` | Each try: expected, found, what it changes |
| `build-plan.md` | `build` | Steps, each with its question; parts to order, to buy nearby, at hand, **not to buy** |
| `assembly.md` | `build` | Written when the parts have come, from the parts that came |

Every number has a label: `given`, `measured`, `data sheet`, `shop page`, `estimated`.

**3D** is made by Claude's 3D Builds where it is there, else by an installed CAD skill, else as a
drawing to scale (`physical.maker`). Before the first 3D Builds model, the skill says that it is kept
on the person's claude.ai account, and waits.

## What is taken over

From the local branch, moved to its new place and not written again: the check that each signal has a
part and each part its power (`check-device.py`), the five criteria for a body, `review`'s part on a
body, `prototype`'s page with a body and its screen, and the hand-over to 3D.

Left there: the `hardware` skill itself, and the changes to digital skills that 1.2.0 already
settled in its own way.

## What is known, and is not

One run each, with different judges, on two invented devices:

| | Device 1, of 25 | Device 2, of 37 |
|---|---|---|
| Claude alone | 19 | 35 |
| Three skills, first | 24 | 35 |
| Three skills, after repairs | 20 | 33 |
| One skill, a third of the length | 18 | not run |

These cannot be told apart, so **no gain over Claude alone has been shown**. All of them gave a full
brief and asked for everything at once. Nobody chose on the way, and nothing was picked up later,
which is what this design is about. Whether that helps is not known.

The earlier rule was that a skill which does not beat Claude alone is not published. The author has
since decided that physical goes in. So the condition for release becomes the one below, and the
README says what was measured and claims nothing more. **(call)**

## Proof

Expectations are written before a run and not changed after it. The devices are invented.

| What | Expected |
|---|---|
| A short request, "a small light that tells me when to stand up" | Mode `physical`, said and not asked; what is assumed is listed; it stops after its own step |
| The same device in a new conversation, from its files only | Goes on at the right step; no choice made earlier is changed |
| "Make it walnut", during `sketch` | Kept for later, not acted on |
| A battery too thick for the wanted form | Found before the 3D |
| An event no part can notice | Named by `design` or `review` |
| A device with an app | One line each on where body and screen disagree |
| A digital request, run on 1.3.0 and on this | No `device.md` opened; no worse by the same key |
| "와이어프레임 먼저", "코드로 구현해줘" | `sketch` and `build` answer |

**Released when** every line holds, and the last two hold with no exception. A line that fails is
repaired or its promise is taken out.

## Approaches

| | Shape | Gains | Costs |
|---|---|---|---|
| A | One new skill, `hardware`, that leads the whole process | The process is in one place; digital skills are not touched | One skill does everything; tried in a shorter form and showed no gain |
| B | Three new skills | Each is called when needed | Three more commands |
| **C with a mode, taken (decided)** | The skills there are, each in two modes | No new command; one spec, one review, one set of tasks for a mixed product | Nine skills change; digital has to be proved again |

## Order of work

1. The two names, everywhere, with no other change. The full check passes
2. The mode: where it is found, `meta.mode`, `prd` writing its line
3. `sketch`, `prototype` and `design` in `physical`, and interaction in both modes. The runs of these
4. **Stop and show the author.** If the steps do not help, the rest is not built
5. `research`, `prd`, `build`, `review`, `qa`, `task`. The rest of the runs
6. READMEs with both orders, `connections.md`, `defaults.yaml`, the changelog, 2.0.0

Publishing is a go of its own.

**Cost, estimated** from earlier runs of 170,000 to 290,000 tokens each: about 800,000 for step 3 and
about 1,000,000 for step 5. It is told again before each.

## Calls made for the author

1. The mode is worked out and said, and asked only when it cannot be told
2. `digital` when nothing speaks of a body
3. `sketch` leaves a file in `physical` and none in `digital`
4. The files, and which skill writes which
5. The condition for release, in place of beating Claude alone
6. `sketch`, `prototype` and `design` first, with a stop after them
7. Version 2.0.0
