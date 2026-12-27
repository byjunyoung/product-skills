# Handing the form over to be modelled

`physical.maker` decides who makes it. At `auto`, the first of these that is there, and one line says which.

| | It is there when | What it gives |
|---|---|---|
| `3d-builds` | `list_types` of the artifacts connection shows a type for 3D objects | A model in the browser that turns and moves, a scene to try it in, a fit and load check, files for printing |
| `cad` | A CAD skill is installed, such as `text-to-cad:cad` | A model on this computer, with its own checks |
| `drawing` | Always | One HTML page, to scale: each side, the opened view with the parts at their size, a section, and a view from where the person who uses it is |

One the settings name and that is not there: say so and offer the next.

**Before the first 3D Builds model, say where it goes**: it is kept on the person's claude.ai account, private to them. A product that is not public may not be allowed there. Wait for the answer. Then read the instructions the type carries, each time: they change with its releases.

**The brief says what, never how to model**: what it is and who uses it where, how it is made and opens, sizes that are fixed and sizes that can give, every part inside with its size, how each control moves and what stops it, the signals, what the person ruled out. Nothing that is not in the brief is added.

## What comes back

- Every fixed size, read from the model itself, within 0.2 mm or the brief's tolerance
- Every part is inside, nothing overlaps, each control moves as far as it should. A check that says *unknown* is written down as unknown
- What is in the model and not in the brief is named, and taken out unless it is needed to make it
- A picture from where the person is: a dial can hide the light under it from a chair, and a front view does not show that

A simulated result is called one. The link and the version go in `form.md`, and the next change starts from the live one, since the person may have changed it by hand.
