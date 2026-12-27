# Design a body

For `physical` and `both`. Takes the place of the five Figma documents for the body; screens go on as always. Three pieces of work, **each with its own go, in this order**. Asked for one, do that one.

Read `sketch.md` and `log.md` first: the chosen direction and what a try showed. Without them, say what is assumed in their place. Load the criteria with `--only-physical`.

## 1. Form

1. **The inside.** Every part that goes in, at its data sheet's size, in one table. The first two headings stay as they are, since a script reads them:

```
| Part | Kind | Size, mm | Label and link | Where it sits |        Kind: board, sensor, light, sound, power, control, other
```

2. **The first sizes.** A sketch has none. Take them from the parts, the hand and *Limits* in `sketch.md`. **The sum**: along each side, with walls, gaps, cables and the way in to put it together. **It does not fit: stop, before any 3D**, and say by how much and what could give
3. **Every visible element has its reason**, or goes
4. **Drawn to scale for the first time**: front, side and top at one scale, a hand or a thing everybody knows beside them. What the sketch promised and the sizes do not allow is said. On a yes, **the whole product in 3D**, by [`model.md`](model.md), in one grey. Parts that are guessed are marked as guesses
5. **From where the person is**: seated, standing, across the room. A dial can hide the light under it

`form.md`: sizes, Parts, the sum, visible elements and reasons, what changed from the sketch and why, the model's link and version.

## 2. Interaction

[`interaction.md`](interaction.md), the part *On a body*. After each change:

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/check-device.py <the device's folder>
```

Exit 1 names what is missing: add the part, choose it, or take the signal out. Exit 2: a table is not there. A part added here goes through the sum again.

## 3. Material and colour

Not before the person has settled the form. Take up what stands under *For later*. Two or three combinations on the same model from the same side: material, colour, finish, and for each how it is made for one piece, how it feels, what a year of hands does to it. One that changes a wall or a joint goes back to the form.

## Ends with

`${CLAUDE_PLUGIN_ROOT}/_common/hand-over.md`, then `hand-over-device.md` beside it. What was settled, what is `estimated`, which criteria it breaks, what the check said. In `both`, each place where the body and a screen differ. Next: `/product:review`, before money is spent.
