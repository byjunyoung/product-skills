# Mode: a screen, a body, or both

`digital`, `physical` or `both`. It belongs to the product, so every skill works in the same one. The first of these that answers:

1. What the person says now: "sketch this as a physical one". For this run only
2. The product's spec: a line `Mode: physical` near its top, or `mode` in its front matter
3. The device's folder: one with a `sketch.md`, `form.md` or `interaction.md` is `physical`, or `both` where it names an app or a screen of ours beside it
4. `meta.mode` in the settings, unless it is `auto`
5. The request. Something to hold, press, wear or stand on a table: `physical`. With an app or a site of its own: `both`. **Nothing that speaks of a body: `digital`**

Say it in the first message, with where it came from: `Mode: physical, from the request`. Never ask about it by itself. Where the request fits two and what is made would differ, take the likelier and say what the other would have been.

- `digital`: go on. No `device.md` is opened, and nothing more is said about it
- `physical`: read `device.md` beside the skill. It says what it takes the place of; the rest of the skill holds
- `both`: the body by `device.md`, the screens as in `digital`, and one list of where they meet

## The folder of a device

`physical.dir`, one folder per device (null: ask once when there is something to write, offering the current folder). A skill writes only its own files, whole, on a go, and reads the rest:

| File | Written by | Holds |
|---|---|---|
| `sketch.md`, `sketch.html` | `sketch` | What was said and what is assumed, the rough ideas, the chosen one, the role of each control |
| `form.md` | `design` | Sizes, parts inside, the model, finish |
| `interaction.md` | `design` | What happens and how the device answers |
| `build-plan.md`, `assembly.md`, `code/` | `build` | Questions in order, parts to order, how it goes together, the program |
| `log.md` | whoever tries something | A line per try: date │ question │ expected │ found │ what it changes |

## The steps of a body

```
prd  →  research  →  sketch  →  prototype  →  design  →  review  →  build  →  qa
        what is      which      the largest   form, answers,
        there        direction  unknown       then material
```

- **One step at a time.** End where this skill's part ends, with what the person has to choose and one line naming the next step. Never start it
- Steps are skipped and come again. What a skipped one would have settled is listed as assumed
- **Starting, read the folder first.** What was chosen stays chosen. Say where the work stands in one line, and from that take the step: a sketch with no try in `log.md` goes to `prototype`, a try that was a yes to `design`. When the person only says *go on*, that is the skill to use, even if another one was opened first. A reason to change a choice is put to the person, not acted on

## Holds in every step

- **What the person said, and what is assumed, in two lists.** A control, a sensor, a light or a camera nobody named is asked about or left out. When they dislike a part, ask whether it is needed before offering a better one
- **Every number has a label**: `given`, `measured`, `data sheet` or `shop page` with its link, or `estimated`. A part without a sheet is `not confirmed`
- **Material and colour wait for the form.** A wish that comes early goes in the file under *For later*, word for word
- *Works* is said of what somebody saw working, with when. *Safe* is not said. Mains wiring and a battery pack of one's own are not written as steps
- A weapon, a part of one, or a replica: not done
