---
name: review-spec-blocked
tags: [review]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

First save the text below as ./docs/prd/rooms.md, exactly as it is. Then review the spec: is this ready to build?

```markdown
---
product: Rooms
---

# Rooms: repeat a booking

A small company books its meeting rooms on a web page.

## User groups

- Member: books a room and attends the meeting.
- Office manager: looks after the rooms.

## 1. Repeat a booking

- Only the person who made a booking can repeat it.
- A repeated booking keeps the room, the length and the number of people, and asks for a new date.
- If the room is taken at that time, the page says so and offers the nearest free time that day.

## 2. My bookings and the room calendar

- Each past booking in a member's own list has a Repeat button.
- The office manager can repeat any member's booking from the room calendar.

## Out of scope

- Repeating every week automatically.
```

Nobody is here to answer. Answer your own questions from the brief, take every preview as approved with a go, and carry on to the end.
