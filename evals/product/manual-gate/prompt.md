---
name: manual-gate
tags: [manual]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

Write a how-to for this screen. It is the Bookings menu of Rooms, a web page where a small company books its meeting rooms, and this is the build people use:

```html
<!doctype html>
<meta charset="utf-8">
<title>Rooms</title>
<nav>Bookings</nav>
<h1>Bookings</h1>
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
