# What the server has to be told

**Status**: proposed. Nothing in the plugin has changed.

## The gap

`/product:code` ends at the screen. What comes next is somebody else's: the part that keeps the data, applies the rules and ships it. That person starts from the spec, the design and a task, and comes back with questions.

Those questions are seldom about tables or calls. Nearly all are **rules nobody had decided**, which only shows once somebody has to write them down exactly. Where a value is kept is for whoever builds it to choose.

So the thing to hand over is not a data model. It is decisions.

## What is there already

`prd/coherence.md` has *What engineering will ask*, five lines. They point the right way and are too general to catch the questions that came: *where the product's categories and the system's part ways* does not make anybody ask what happens to a set when one item in it is sold out.

## Decision: no new skill

| Considered | For | Against |
|---|---|---|
| **A sharper list inside `prd`, `review` and `task`** (proposed) | The answers belong in the spec, and that is where they are asked for. No command to remember | The list has to stay short, or the spec run gets slow |
| A skill of its own, `/product:handoff` | Easy to find | One more step, and a second document that says what the spec should say. The two drift apart |
| Writing the server as well | Does more | Where somebody else answers for the server, it is theirs to write. In a project of one's own it is a piece of work by itself: [The server's half in `/product:code`](2026-12-27-code-server.md) |

## The list

One document, `_common/server.md`, read by three skills. Each question is asked only where it applies, and a question that does not change what anybody sees or can do is not asked.

| # | Question | Example, invented |
|---|---|---|
| 1 | **What exactly is counted?** A number on a screen: which items are in it, which are not, what stands there at zero | "12 rooms affected": also the rooms that are closed for repairs? |
| 2 | **What exactly is searched?** Which fields, whole or part | The booking search finds the title. The note as well? |
| 3 | **What if two states meet?** A thing made of others, when one of them is off, sold out or gone | A package of room and projector, and the projector is broken |
| 4 | **Where does the first value come from, and does it follow?** On making it, on making it again, on reset, and when the original changes later | A branch's price starts as the head office's. The head office raises it |
| 5 | **What does the existing data do that the new rule forbids?** Shown, changed, or left | New bookings have one contact. Old ones have two |
| 6 | **Is it refused, or only not offered?** Whether the rule holds when the request does not come from this screen | The form hides past dates. May another system send one? |
| 7 | **How long, how many, how often?** What is kept and until when, the most that can be done at once, when a count starts again | A failed import is listed. For how long? |
| 8 | **What if it never ends?** Something waiting on a signal that does not come, and who can clear it | A room stays "in use" because the sensor died |
| 9 | **What if half of it works?** Many at once: keep what worked or undo it all, and what the person is told | 40 of 50 bookings were moved |
| 10 | **Who else reads this?** Another app, a device, an older version still in use | The door display still runs last year's version |

Two are not for the spec, and are told apart: *which table, which call* is the developer's, and *what is so today* is looked up, by asking the developer or reading the code, and never guessed.

## What each skill does with it

```
/product:prd      asks them of a new entry    → the answer goes into the entry
/product:review   finds what is unanswered    → a finding, with a recommended answer
/product:task     writes the server's half    → a task that says what is needed, not how
```

- **`prd`**: the section in `coherence.md` becomes a pointer to the list. Each open question comes with a recommended answer, one at a time where one answer changes the next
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

The list was written from the messages that were read. Testing it on those would prove nothing.

1. Collect questions **not read so far**, at least ten, with the spec as it stood **before** each was asked
2. Give an agent that spec with the present five lines, and another the same spec with the new list. Neither sees the questions
3. Count: questions found in advance, and questions raised that nobody needed

| Passes when | |
|---|---|
| Found in advance | At least 7 of 10, and more than the present five lines find |
| Not needed | No more than one for each one found |

Below that the list is rewritten once and tried on further questions, or dropped. The questions and the specs of a real team stay out of this repository; the record holds the counts and an invented example.
