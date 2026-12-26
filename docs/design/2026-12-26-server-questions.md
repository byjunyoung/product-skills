# What the server has to be told

**Status**: tried once, not shown to be better, not built. The five lines in `prd/coherence.md` stay. See *What the trial showed*.

## The gap

`/product:code` ends at the screen. What comes next is somebody else's: the part that keeps the data, applies the rules and ships it. That person starts from the spec, the design and a task, and comes back with questions.

Few of those questions are about tables or calls. Most are **rules nobody had decided**, which only shows once somebody has to write them down exactly. Where a value is kept is for whoever builds it to choose.

So the thing to hand over is not a data model. It is decisions.

## What is there already

`prd/coherence.md` has *What engineering will ask*, five lines. They point the right way and are too general to catch the questions that came: *where the product's categories and the system's part ways* does not make anybody ask what happens to a set when one item in it is sold out.

## Decision: no new skill

| Considered | For | Against |
|---|---|---|
| **A sharper list in the place of the five lines** (proposed) | The answers belong in the spec, and that is where they are asked for. No command to remember, no second list | It has to stay short, or the spec run gets slow |
| The same list in a document of its own | Easy to point to | Half of it repeats what `coherence.md` checks already. Two lists drift apart |
| A skill of its own, `/product:handoff` | Easy to find | One more step, and a second document that says what the spec should say. The two drift apart |
| Writing the server as well | Does more | Where somebody else answers for the server, it is theirs to write. In a project of one's own it is a piece of work by itself: [The server's half in `/product:code`](2026-12-27-code-server.md) |

## The list

It takes the place of the five lines in `prd/coherence.md`, which `prd` and `review` read today. What an item further up in that document asks already is said once, in the sharper words. Each question is asked only where it applies, and a question that does not change what anybody sees or can do is not asked.

They stand in the order in which they come up, the most frequent first.

| # | Question | Example, invented |
|---|---|---|
| 1 | **What if two states or two rules meet?** Also a thing made of others, when one of them is off, sold out or gone | A package of room and projector, and the projector is broken |
| 2 | **Where does the first value come from, and does it follow?** On making it, on making it again after it was deleted, on reset, and when the original changes later | A branch's price starts as the head office's. The head office raises it |
| 3 | **What exactly does this word mean?** A word that decides something: a state, a format, "active", "recent" | "The code has the wrong format." Which one is right? |
| 4 | **Who else reads this?** Another app, a device, an older version still in use | The door display still runs last year's version |
| 5 | **What does the existing data do that the new rule forbids?** Shown, changed, or left | New bookings have one contact. Old ones have two |
| 6 | **How long, how many, how often?** What is kept and until when, the most at once, and whether it comes again | A failed import is listed. For how long? |
| 7 | **What if there is nothing?** Nothing entered, nobody chosen, zero, a figure that was never collected: whether that is allowed, and what stands there | A room without a photo |
| 8 | **What exactly is counted?** Which items are in the number and which are not | "12 rooms affected": also the rooms that are closed for repairs? |
| 9 | **What does the person see when it does not work?** Also for a reason nobody expected | The mail service is down while a booking is made |
| 10 | **Who may see it, and who may do it?** | Does the search show a guest's phone number to the front desk? |

How it looks, and two documents that disagree, come up as often. `/product:design` and the first part of `coherence.md` have those.

Four more come up too seldom to be asked every time. *What if it never ends* is item 7 of `coherence.md`. *Is it refused, or only not offered*, *what if half of it works* and *what exactly is searched* are for whoever builds the server, and go to [its half of `code`](2026-12-27-code-server.md).

Two are not for the spec, and are told apart: *which table, which call* is the developer's, and *what is so today* is looked up, by asking the developer or reading the code, and never guessed.

## What each skill does with it

```
/product:prd      asks them of a new entry    → the answer goes into the entry
/product:review   finds what is unanswered    → a finding, with a recommended answer
/product:task     writes the server's half    → a task that says what is needed, not how
```

- **`prd`**: asks the list where it asks the five lines today. Each open question comes with a recommended answer, one at a time where one answer changes the next
- **`review`**: grades by the list as it does by the section today. An unanswered question that somebody would meet blocks; the others are warnings
- **`task`**: where the work has a half behind the screen, the draft offers a pair, screen and server. The server's task holds:

| Part | Holds |
|---|---|
| What the screen needs | Per screen: what it shows, what it sends, when it asks again |
| Rules | The entries' rules by link, and the answers to the list that bear on it |
| Today | What was confirmed about how it works now, when, and by whom. What was not confirmed is said |
| Left to the developer | Named, so that nobody waits for an answer: where it is kept, the shape of the call |

It is filed after the spec is settled and the screen is done, unless the settings say otherwise, because a request that still has open questions comes back.

## Left out

- The data model, calls and code of the server. In a project of one's own that is [the other design](2026-12-27-code-server.md)
- Setting up a repository, checks and previews: a separate piece of work
- A new command and a new required setting

## How it is proved

1. Take questions that had no part in writing the list, at least ten, each with the spec as it stood **before** it came up
2. Give an agent that spec with the present five lines, and another the same spec with the new list. Neither sees the questions
3. Count: questions found in advance, and questions raised that nobody needed

| Passes when | |
|---|---|
| Found in advance | At least 7 of 10, and more than the present five lines find |
| Not needed | No more than one for each one found |

Below that the list is rewritten once and tried on further questions, or dropped. The record holds the counts and an invented example, not the questions and specs that were used.

## What the trial showed

2026-12-27, one run for each list, on three specs as they stood before the work began, with 32 questions that came up afterwards. A third reader compared, without knowing which list was which.

| | Five lines, as today | The ten |
|---|---|---|
| Questions raised, at most fifteen a spec | 45 | 45 |
| Of the 6 that could have been asked from the spec alone and were for planning | 4 | 3 |
| Of all 32 | 6 | 5 |
| Raised and not needed | 6 | 1 |

**It proves nothing either way.** The test asked for at least ten questions that could have been asked early, and there were six. What it does show:

- The ten did not find more. Fewer needless questions is one run, not a result
- 26 of the 32 could not have been asked from the spec: they needed the finished screens, the code or live data. A better list for the spec does not reach those

So the five lines are not replaced. Taking this up again needs specs with more questions of the early kind, and more than one run for each list.
