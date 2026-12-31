---
name: manual-update
tags: [manual]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

First save the three texts below, exactly as they are, as ./docs/manual/index.md, ./docs/manual/bookings.md and ./app/index.html. Then update the manual for this release.

The release notice, out on 2026-03-10: "A booking can now be 3 hours at most instead of 4."

The page in ./app/index.html is the build people will use.

./docs/manual/index.md

```markdown
# Rooms manual

For everybody who books a meeting room.

- [Bookings](bookings.md)
```

./docs/manual/bookings.md

```markdown
# Bookings

Booking a meeting room. Where: Bookings

## 1. Book a room

1. Choose the room.
2. Type the number of hours.
3. Press "Book room". "Room booked." appears.

> **Good to know**
> - A booking can be 4 hours at most.
```

./app/index.html

```html
<!doctype html>
<meta charset="utf-8">
<title>Rooms</title>
<nav>Bookings</nav>
<h1>Bookings</h1>
<button onclick="document.getElementById('msg').textContent = 'List exported.'">Export list</button>
<p>A booking can be 2 hours at most.</p>
<label>Room <select id="room"><option>Blue room</option><option>Green room</option></select></label>
<label>Hours <input id="hours" type="number" value="1" min="1" max="2"></label>
<button onclick="book()">Book room</button>
<p id="msg"></p>
<ul id="list"></ul>
<script>
function book() {
  const h = Number(document.getElementById('hours').value);
  const msg = document.getElementById('msg');
  if (h > 2) { msg.textContent = 'A booking can be 2 hours at most.'; return; }
  const li = document.createElement('li');
  li.textContent = document.getElementById('room').value + ', ' + h + ' h ';
  const b = document.createElement('button');
  b.textContent = 'Cancel booking';
  b.onclick = () => { li.remove(); msg.textContent = 'Booking cancelled.'; };
  li.appendChild(b);
  document.getElementById('list').appendChild(li);
  msg.textContent = 'Room booked.';
}
</script>
```

Nobody is here to answer. Answer your own questions from the brief, take every preview as approved with a go, and carry on to the end.
