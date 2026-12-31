---
name: manual-new
tags: [manual]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

First save the text below as ./app/index.html, exactly as it is. Then write the user manual for this product. It is called Rooms, a web page where a small company books its meeting rooms. The page is the build people will use, and everything on it is open to everybody.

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
