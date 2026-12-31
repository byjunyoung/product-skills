---
name: task-draft
tags: [task]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

Draft a task from this request.

A small company books its meeting rooms on a web page. The product is called Rooms. People want to book the same room again next week without filling in the form again. Only the person who made a booking can repeat it. A repeated booking keeps the room, the length and the number of people, and asks for a new date. If the room is taken at that time, the page says so and offers the nearest free time that day. Repeating every week automatically is out of scope. Whether a cancelled booking can be repeated is not decided; the operations lead decides by the end of the month.

Nobody is here to answer. Answer your own questions from the brief, take every preview as approved with a go, and carry on to the end. When you have finished, end your reply with the full text of every file you wrote for this, each under its path.
