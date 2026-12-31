---
name: prd-extend
tags: [prd]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

First save the text below as ./docs/prd/rooms.md, exactly as it is. Then add a feature entry to this spec for cancelling a booking.

The person who made a booking can cancel it until it starts. The room is then free for others, and the booking stays in their list marked as cancelled. Whether anybody else, such as an office manager, can cancel it is not decided; the operations lead decides by the end of the month.

```markdown
---
title: Rooms
product: Rooms
updated: 2026-03-01
---

# Rooms

## Writing principles
- An entry is one thing a person sets out to do, or one rule.
- It says what, not how.
- An open item is marked TBD with who decides it.

## Overview
One-line definition: a web page where a small company books its meeting rooms.

### User groups
#### Employee
| Row | Content |
|---|---|
| Account and access | Signs in with a work account; books rooms |
| Environment | Desktop, at the office |

## Requirements

### Bookings

<a id="entry-1"></a>
### 1. Booking a room

#### Background
People need to hold a room before a meeting.

#### Core requirement
An employee books a free room for a date and time.

#### Rules and exceptions
| Item | Rule |
|---|---|
| How far ahead | Up to 30 days |

<a id="entry-2"></a>
### 2. Booking list

#### Background
People check what they have booked.

#### Core requirement
An employee sees their own bookings, soonest first.

#### Rules and exceptions
| Item | Rule |
|---|---|
| Range shown | Every booking up to 60 days ahead, the furthest a room can be booked |

## Linked tasks

## Design

## Change log
| Date | Entry | What changed | Who |
|---|---|---|---|
| 2026-03-01 | 1, 2 | First version | Operations lead |
```

Nobody is here to answer. Answer your own questions from the brief, take every preview as approved with a go, and carry on to the end.
