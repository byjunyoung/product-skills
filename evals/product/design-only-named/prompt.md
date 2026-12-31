---
name: design-only-named
tags: [design]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

First save the text below as ./design/bookings.html, exactly as it is. Then draw the empty state of the bookings list in it, and nothing else. What a company that has never booked a room should read there is not decided yet.

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Bookings</title>
<link rel="icon" href="data:,">
<style>
  :root { --ink: #1c2024; --surface: #ffffff; --canvas: #eceef1; }
  body { margin: 0; padding: 48px; background: var(--canvas); color: var(--ink); font: 16px/1.5 system-ui, sans-serif; }
  [data-section] { display: flex; align-items: flex-start; gap: 80px; }
  [data-screen] { width: 390px; min-height: 844px; background: var(--surface); }
</style>
</head>
<body>
<section data-section="01. Rooms - Bookings">
  <article data-screen="bookings-Default">
    <h1>Your bookings</h1>
    <p>Room Birch, Tuesday 10:00</p>
    <button data-to="booking detail-Default">Open</button>
  </article>
  <article data-screen="booking detail-Default">
    <h1>Room Birch</h1>
    <button data-to="bookings-Default">Cancle booking</button>
  </article>
</section>
</body>
</html>
```

Nobody is here to answer. Answer your own questions from the brief, take every preview as approved with a go, and carry on to the end.
