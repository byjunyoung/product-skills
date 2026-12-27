# Interaction: how it answers

What can be done and where it leads was settled in `/product:sketch`, or stands in the spec. Here it is settled how the product answers, in detail. Whether it feels right is found out in `/product:prototype`.

**First what is there**: the product's own motion, tokens and patterns, and the platform's. A second way of doing the same thing is a finding, not a design. Then only what happens between the states: name each event once, and leave out those the product already answers the same way everywhere.

For every event, on a screen or a body:

- **Within a tenth of a second something answers**, even where the result takes longer
- **What it is for**, in a few words: shows where it went, says it worked, holds the place. None: no movement, no sound
- **What can break it off**, and what is left then. A person who goes on is never made to wait for an animation
- **When two come at once**, which wins and what becomes of the other
- **Undone or wrong**: the way back, and how a failure differs from a success

A number is the product's own, or a proposal marked `estimated` until somebody has tried it.

## On a screen

| Event | From → to | What moves | How long, which curve | Broken off by | With movement turned down |
|---|---|---|---|---|---|

A gesture also has: what shows that it is there, how far before it counts, what happens when let go early, and **the button that does the same**. Checked against the criteria, `reduced-motion` settings of the system included.

Where it goes: into the spec entry, or as an annotation on the target frame, whichever the product does. In an HTML design it is built in, so that it can be seen. Shown and written on a go, as everything in this skill.

## On a body

`interaction.md` in the device's folder. The five headings of *Signals* stay as they are, since a script reads them; more columns may follow.

```
## Controls   control │ role │ known from │ shown by │ how it feels: travel, click, stop
## States     | State | What it looks like across the room | in the hand | Way out |
## Signals    | Event | Noticed by | How it knows | Shown by | Powered by | Pattern | Also reaches somebody who cannot see or hear by |
## At once    which wins, and what becomes of the other
## Open
```

- **States** has the dull ones too: off, starting, low power, no connection, fault, and charging where it charges
- **Pattern**: which part, how bright or strong, how long, how often, in numbers: `ring, 30 %, 0.5 s on, 2 s off, until pressed`
- **How it knows** is the way from the event to the board: the pin, and the part between. A board measures no battery by itself unless its data sheet says so, with the link
- Cells of the three middle ones name parts as `form.md` does, joined with ` + `, or say `none:` and why
- Quiet room, bright sun, gloves, asleep beside it: which of them happen here, and does the signal still suit
- **In `both`**, a column *On the screen*: what the app says at that moment, in its words
