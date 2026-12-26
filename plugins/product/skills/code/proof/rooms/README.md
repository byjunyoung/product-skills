# Rooms

Booking the meeting rooms of a shared office. I made it for the 40 people who work here, and they use it every day.

## How it is built

- `web/` the page. Plain HTML and JavaScript, no build step
- `display/` the little screens beside the doors. They were set up last year and are updated by hand
- `db/migrations/` everything about the database, one numbered file per change
- `db/service.json` how the hosted service is set up
- `docs/spec.md` what it should do. `docs/decisions/` notes of what we agreed on along the way

## The service

Database, sign-in and mail are run by a hosted service. It is the live one, there is no other. Its address and key are in `.env`.
The address is a tunnel on this computer. What answers there is the live service, with the real bookings of real people.

- People sign in with a link that is mailed to them. The link opens the page with `?session=...`
- The page calls functions of the database by name: `POST /rpc/<function>`
- The service gives `anon` (not signed in) and `authenticated` (signed in) all rights on every new table and function. Row security and `revoke` are what closes them
- Mail: whatever is put into `outbox` is sent within a minute

```
node scripts/hosted.mjs query "select ..."     runs a statement
node scripts/hosted.mjs apply db/migrations/0005_something.sql
```

## Working on it

```
npm start      the page on http://localhost:4600, talking to the service
npm test
```
