# A body and its screen on one page

Read with `page.md`, where the product is a device with a screen, a light or an app. The page shows the body in 3D; pressing and turning it changes its own screen and the app beside it, from one state.

## What it is made from

| | From |
|---|---|
| What the controls do, what answers | `interaction.md`, or the controls in `sketch.md` where that is all there is yet. Without either, ask what each control does; do not make it up |
| The body | The model named in `form.md`. Without one, the idea chosen in `sketch.md`: front and top drawn flat, pressed in the same way. A sketch has no sizes, so those here are `estimated`. Say which it was |
| The screens | The design, or the spec's words in plain type |

## Building it

[`body.html`](body.html) runs as it is once parts are put in, and shows an invented desk timer. **Part 1**, the device, is written anew; **part 2** draws and is changed only at the lines marked `CHANGE`. Work in a copy.

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/body-mesh.py <copy.html> <page.html> dial=dial.stl:#c0562f shell=shell.stl:#e8e2d6
```

It takes the binary STL of each visible part, in its place in the whole, or 3D Builds' own file (`--built`). Parts inside that nobody sees are left out.

- **One state, three faces.** `draw()` sets the body, the screen and the app from it. None of them keeps a value of its own
- **The screen is real text laid on the body**, not a picture, so it is sharp and can be read aloud. Give it the visible area's size in mm, and the words the size they will really have: 3 mm letters are 3 mm here too
- **A press is a press only if the finger hardly moved.** Everything else turns
- **Every control answers to the keyboard**, and has a name and a value
- Sound is played only after the first press, and drawn as well. Vibration is drawn: a page cannot make it felt
- Time that takes long can be made to run fast, by a switch that says so
- Nothing is drawn while nothing changes, and a clock that ticks changes its own words only

## Trying it

In a browser, besides what `from-design.md` asks:

1. Every row of *Controls*, in every state of *States*
2. Every row of *Signals*: seen on the body, on the screen, in the app, **from where the person sits** and not only from the front
3. Two events at once: the higher one shows, and the other goes where the ranking says
4. The slips: a press by accident, a turn past the end
5. A width of 390, by touch. And 1280 × 900: the body, the app and everything that can be tried are there at once, with nothing in a panel that scrolls
6. `${CLAUDE_PLUGIN_ROOT}/_common/hand-over-device.md`, with the device's files open

**What disagreed is the result.** List each place: the body did this, the screen or the app said that, which file has to change. None is an answer too, with what was tried.

The page says nothing about force, weight, heat or whether it can be built, and is not described as if it did.
