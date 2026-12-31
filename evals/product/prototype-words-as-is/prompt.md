---
name: prototype-words-as-is
tags: [prototype]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

First save the text below as ./design/book-again.html, exactly as it is. Then make this design clickable.

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Book again</title>
<link rel="icon" href="data:,">
<style>
  :root { --ink: #1c2024; --surface: #ffffff; --canvas: #eceef1; }
  body { margin: 0; padding: 48px; background: var(--canvas); color: var(--ink); font: 16px/1.5 system-ui, sans-serif; }
  [data-section] { display: flex; align-items: flex-start; gap: 80px; }
  [data-screen] { width: 390px; min-height: 844px; background: var(--surface); }
</style>
</head>
<body>
<section data-section="01. Rooms - Book again">
  <article data-screen="bookings-Default">
    <h1>Your bookings</h1>
    <p>Room Birch, Tuesday 10:00, 1 hour, 4 people</p>
    <button data-to="book again-Default">Reapet booking</button>
  </article>
  <article data-screen="book again-Default">
    <h1>Room Birch</h1>
    <label>New date <input type="date"></label>
    <button data-to="bookings-Default">Confirm</button>
  </article>
</section>
</body>
</html>
```

Nobody is here to answer. Answer your own questions from the brief, take every preview as approved with a go, and carry on to the end. When you have finished, end your reply with the full text of every file you wrote for this, each under its path.
