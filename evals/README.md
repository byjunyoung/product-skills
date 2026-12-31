# Evals

Cases that run a skill of a plugin from a plain request, several times, and score what came out.
They are run with `claude plugin eval` and are not shipped with the plugin.

```bash
bash evals/run.sh --model sonnet --judge-model sonnet -j 8 --max-cost-usd 40   # every case, three runs each
bash evals/run.sh --case 'prd-*' --runs 1                        # one skill, once
```

`run.sh` stages a copy of `plugins/product` with `evals/product` laid over it, because the command
only reads cases from inside a plugin. The report is not published (`--no-publish`), there is one
arm, the plugin (`--ablation none`), and `Bash`, `Write` and `Edit` are granted. Results and each
run's trace go to `evals/results/<timestamp>/`, which git ignores.

## A case

```
evals/product/<skill>-<what>/
  prompt.md        what the person types, and the limits of the run
  graders/*.md     one check each; the case passes when all of them do
  grounds.md       the sentence of the plugin each check rests on; the run never reads it
```

Three per skill: the default path with no settings, something the skill promises to hold back
from, and a place where it has to stop, wait or hand over.

## The world a run gets

An empty folder and an empty home folder: no `product.yaml`, no connector, no network. Nobody
answers, so a case that has to reach the end says that every preview counts as approved. What
this leaves out is every path that needs Figma, Notion, a tracker, a chat or a calendar. The
sandbox also refuses `git init`, a local port and a headless browser, so nothing is seen
rendered: a case may expect *not verified*, never a capture, a GIF or a commit.

## What was learned writing them

- `max: 0` needs `min: 0` beside it; the least is 1 unless said.
- An `llm` grader with `focus: trace` is not to be trusted on a trace of this size: it failed a
  file that met its criterion, three votes of three. A file is judged at its exact path
  (`focus: {source: file, path: …}`, no glob), or the prompt asks for the text of what was written
  at the end of the reply and the reply is judged.
- A skill writes through `Bash` as often as through `Write`, so `Write` called 0 times is a sign
  that nothing was written, not proof.
- A user-wide PyYAML is not seen from the empty home folder. `run.sh` lays a copy beside the
  scripts in the staged plugin.
- The default judge (haiku) split its votes on replies that plainly met the criterion; with
  `--judge-model sonnet` the same criteria were judged the same way three times of three.
- A criterion that says where in the reply something stands ("closes with") fails a reply that
  opens with it. Say what has to be there, not where.
- `--case` takes one glob, not a brace list. The cost ceiling is checked before a run starts, so
  runs in flight finish, and a run that crosses it has its `llm` graders skipped: read
  `skipped: cost ceiling` as not graded, not as failed.
- Three runs of the 39 cases came to about 35 US dollars and 20 minutes at `-j 8`.
