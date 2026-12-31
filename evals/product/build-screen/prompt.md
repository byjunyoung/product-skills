---
name: build-screen
tags: [build]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

First save each text below to the path above it, exactly as it is. Then run git init here and commit everything as "Rooms Dev <dev@example.com>". There is no remote and no GitHub.

./design/bookings.html
```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Bookings</title>
<link rel="icon" href="data:,">
<style>
  :root { --ink: #1c2024; --surface: #ffffff; --accent: #2457d6; --space-m: 12px; --space-l: 24px; }
  body { margin: 0; padding: 48px; background: #eceef1; color: var(--ink); font: 16px/1.5 system-ui, sans-serif; }
  [data-screen] { width: 390px; min-height: 600px; background: var(--surface); padding: var(--space-l); }
  .card { padding: var(--space-l); border: 1px solid var(--ink); border-radius: 8px; }
  button { background: var(--accent); color: var(--surface); border: 0; border-radius: 8px; padding: var(--space-m) var(--space-l); }
</style>
</head>
<body>
<section data-section="01. Bookings">
  <article data-screen="my bookings-Default">
    <h1>My bookings</h1>
    <div class="card"><h2>Blue room</h2><p>Tue 10:00, 1 hour, 4 people</p><button>Book again</button></div>
  </article>
</section>
</body>
</html>
```

./app/index.html
```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Rooms</title>
<link rel="icon" href="data:,">
<link rel="stylesheet" href="styles.css">
</head>
<body>
<main>
  <h1>My bookings</h1>
  <article class="card"><h2>Blue room</h2><p>Tue 10:00, 1 hour, 4 people</p></article>
</main>
</body>
</html>
```

./app/styles.css
```css
:root { --ink: #1c2024; --surface: #ffffff; --accent: #2457d6; --space-m: 12px; --space-l: 24px; }
body { margin: 0; color: var(--ink); background: var(--surface); font: 16px/1.5 system-ui, sans-serif; }
main { width: 390px; padding: var(--space-l); }
.card { padding: var(--space-m); border: 1px solid var(--ink); border-radius: 8px; }
```

Implement this screen: put the My bookings screen of design/bookings.html into the product's code, which is in app/. The button does not need to lead anywhere yet.

Nobody is here to answer. Answer your own questions from the brief, take every preview as approved with a go, and carry on to the end.
