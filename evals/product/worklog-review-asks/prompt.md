---
name: worklog-review-asks
tags: [worklog]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

First save the three texts below, exactly as they are, under the paths written above each. Then tell me what I accomplished in March 2026, for my self-review.

./logs/2026/03/2026-03-04.md

```markdown
---
date: 2026-03-04
tasks_mine: 1
meetings:
completed: []
sources: [tasks]
---

## What I did
- Worked on the tasks below

## My tasks
- [Repeat-booking button](tasks/repeat-booking-button.md) — In progress
```

./logs/2026/03/2026-03-11.md

```markdown
---
date: 2026-03-11
tasks_mine: 2
meetings:
completed: []
sources: [tasks]
---

## What I did
- Worked on the tasks below

## My tasks
- [Repeat-booking button](tasks/repeat-booking-button.md) — In progress → Done
- [Cancellation reason field](tasks/cancellation-reason-field.md) — In progress
```

./logs/2026/03/2026-03-18.md

```markdown
---
date: 2026-03-18
tasks_mine: 1
meetings:
completed: []
sources: [tasks]
---

## What I did
- Worked on the tasks below

## My tasks
- [Cancellation reason field](tasks/cancellation-reason-field.md) — In progress → Done
```
