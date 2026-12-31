---
name: task-contract
tags: [task]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

First save the text below as ./tasks/repeat-booking-button.md, exactly as it is. Then write the done conditions and QA steps for this task.

```markdown
---
title: Repeat-booking button
project: Rooms
status: Not started
priority: medium
assignee:
ticket:
---

## Context
| | |
|---|---|
| Request source and link | Operations lead, in the weekly meeting |
| Initial request | A past booking in "My bookings" gets a "Repeat" button. Only the person who made the booking can repeat it. A repeated booking keeps the room, the length and the number of people, and asks for a new date. If the room is taken at that time, the page says so and offers the nearest free time that day. |
| Scope Out | Repeating every week automatically |
| Undecided | Whether a cancelled booking can be repeated. The operations lead decides by the end of the month. |
```

Nobody is here to answer. Answer your own questions from the brief, take every preview as approved with a go, and carry on to the end.
