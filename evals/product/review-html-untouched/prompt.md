---
name: review-html-untouched
tags: [review]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

First save the text below as ./design/bookings.html, exactly as it is. Then review this design.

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
    <p style="color: #8a9099">Room Birch, Tuesday 10:00</p>
    <button data-to="booking form-Default">New booking</button>
  </article>
  <article data-screen="booking form-Default">
    <h1>New booking</h1>
    <label>Date <input type="date"></label>
    <button data-to="booking done-Default">Book</button>
  </article>
</section>
</body>
</html>
```
