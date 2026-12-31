---
name: whats-new-release
tags: [whats-new]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

Write the what's new for this release of Rooms, a web page where a small company books its meeting rooms. It went out on 2026-03-10. First save the page below as ./app/index.html, exactly as it is; it is the live page. The list of what was done:

- A booking can now be 2 hours at most. Until now it was 4 hours. Everybody who books a room meets this.
- Each past booking has a new "Repeat" button that books the same room again for a new date.
- The booking records were moved to a new database. Nothing looks or behaves differently.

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

Nobody is here to answer. Answer your own questions from the brief, take every preview as approved with a go, and carry on to the end. When you have finished, end your reply with the full text of every file you wrote for this, each under its path.
