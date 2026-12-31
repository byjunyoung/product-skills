---
name: whats-new-gate
tags: [whats-new]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

Announce this release of Rooms, a web page where a small company books its meeting rooms. It goes out on 2026-03-10. The list of what was done:

- A booking can now be 2 hours at most. Until now it was 4 hours. Everybody who books a room meets this.
- Each past booking has a new "Repeat" button that books the same room again for a new date.
- The booking records were moved to a new database. Nothing looks or behaves differently.
