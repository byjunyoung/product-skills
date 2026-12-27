# Build a device that works

For `physical` and `both`. Takes the place of *Building it* and *The server behind the screen* for the body; an app of ours beside it goes by those as always. The end is **one that works**, not a series, a certificate or a circuit board of one's own.

Read the device's folder first. Without `form.md` or `interaction.md`, say what is assumed in their place; a question about how it works can start without them.

Not reviewed yet: say so in a line, and that `/product:review` before money is spent is free. Go on if they came for the plan.

Ask, once and together, beside the plan and not before it, what nobody has said: what is at hand, what the person has built before, what they may spend, by when, in which country. **They decide the money. Nothing is ordered here**, and *order everything* is answered with the list for the first level that needs parts, and after which answer to order it.

## 1. The plan

**What is not known**, sorted by what hurts most if the guess is wrong. What `log.md` has answered is closed.

**Levels, one question each.** Level 0 buys nothing: a try in `log.md` that was a yes is one, else `/product:prototype`. Where the files have since named a larger unknown, whatever can be tried of it for nothing comes before the first order. After it each level says, before it is built, *yes looks like*, *no looks like*, *stops or changes*. A level is a day or a weekend of this person's work. Works-like comes before looks-like, and they come together late.

**Parts**, one table with a column that says which: to order · nearby · probably at hand · later · **not to buy**, with the reason. A stand-in that is cheaper than the final part is fine for a level whose question it answers; say what it cannot show. Only the next level is worked out to exact models; a later one gets a guess of the money, marked so. Per part: what it is for │ exact model │ price and the day it was seen │ link │ data sheet │ what to use if it is sold out. The next level with delivery, at its upper end, stays within what may be spent. **Say in the first lines how far that money goes** towards the whole device, the later levels as a guess: they decide on that, not on the first order.

**Check them against each other, from the data sheets**: voltage and logic level, the most current drawn at once against what the supply gives, pins taken twice, connectors, size against `form.md`, a library for this board. A line per check with what was read. No sheet, or one that leaves the value out: `not confirmed`, and how to try it alone first.

**What can hurt stands beside the part**: lithium cells, heat, a motor that pinches. A bought module with protection comes before a bare one.

```
# {device}: build plan
Mode · date
## Said          ## Assumed
## Unknown     question │ what a wrong guess costs │ answered by
## Levels      n │ question │ made of │ yes looks like │ no looks like │ stops or changes
## Parts       Part │ Kind │ list │ for level │ model │ price, seen on │ link │ data sheet │ instead
## Checked     what against what │ read where │ result
```

`check-device.py` on a copy of the folder with the plan in it, since nothing is written yet; it reads parts and signals and not prices. Then `build-plan.md` whole, for a go. A level can become a task: `/product:task`.

## 2. While it is built

- **`assembly.md` is written when the parts are here**, from the parts that came: read the marking, ask for a photo where two versions exist. One action a step, what it should look like after, and a test before the next thing hides it. Power goes on last, after the check for a short
- **The program** sits in the device's folder under `code/`, no larger than the level's question, tried with one part at a time. Its rules are those of `interaction.md`, in the same numbers, and can be run on this computer without the board. That it runs here is not that it works there
- **`log.md`, the line first**: *expected* copied from the plan before the try, *found* after it. What the person told is `reported`, what a photo or a printout shows is `seen`
- Something fails: one cause at a time, the cheapest check first, and what each outcome would mean. After three tries on one cause, ask whether the level still needs this part
- What the build taught goes back: a size into `form.md`, an answer into `interaction.md`, a promise into the spec. Name the file and the line; change it on a go

## Ends with

`${CLAUDE_PLUGIN_ROOT}/_common/hand-over.md`, then `hand-over-device.md` beside it. The level reached and its answer, what it shows and what it does not, what is spent, what the next level would cost, the next single thing to do. Once it works: `/product:qa`.
