# A product with a body

Read at step 3, where the device's folder under `physical.dir` has an `interaction.md` or a `form.md`, or the person hands one over. A `sketch.md` alone is judged on its controls and its limits, and the rest is *not designed yet*, no finding.

**First the check**, and what it names is a finding, `[made by nothing]`; exit 2 means a table is not there: go through every signal by hand, what notices it, what shows it and what powers it, and say that it was done so. With no parts named by model there is nothing to buy yet, and the report's first lines say that:

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/check-device.py <the device's folder>
```

**Then the sums of `form.md`, added up again** from its own Parts table: along each side, the hours, the money. One that does not come out, or passes a limit the person gave, is `[does not add up]`, blocking. So is a choice in `sketch.md` that `form.md` or `interaction.md` changed without saying so.

Load the criteria once more with `--only-physical`, and judge those on the two files, by sections 3 and 4 of `usability.md`. They are usability findings, reported and counted there; in place of a frame and node id, each names the file and the row.

## Three sides, row by row

List every control, every signal and every state of `interaction.md`; every place a screen speaks of the body (*press*, *turn*, *hold*, a drawing of it, a colour of its light); every spec entry with a visible or felt result. Then compare. What differs is reported and counted with the match track, after a line of its own: `device rows: 15 · told the same on a screen or needing none 10 · differing 2 · on one side only 2 · answered by nobody 1`.

| Tag | What it is | Grade |
|---|---|---|
| `[no such control]` | A screen, a message or the spec names a control or a signal the body does not have, or by another name | blocking |
| `[two answers]` | One event is told one way on the body and another on a screen: a colour, a word, a time, an order | blocking |
| `[nobody answers]` | A spec entry has a result that neither the body nor a screen gives | blocking |
| `[made by nothing]` | A signal has no part in `form.md` or the parts list that notices it, shows it or powers it | blocking |
| `[far from its control]` | What explains a control is not beside it, or cannot be seen from where the person is | warning |
| `[one side only]` | A state that matters is on the body and never in the app, or the other way, and nobody has said why | warning |

**About to spend money**: above the findings, a short table of the ones whose answer can change a part, each with the part. One fault gets one finding. Where a tag and a criterion say the same thing, it is the criterion's. Where the spec asks for a state on a screen and none shows it, it is `[not drawn]` of `match.md` and not `[one side only]`.

Whether a size suits the hand or a wall is strong enough is not judged here: `form.md` says what was checked and how. A model that nobody has opened is named under *Not looked at*. The repair is `/product:design` for a control, a signal or a part, and the screen's or the spec's own skill for the rest.
