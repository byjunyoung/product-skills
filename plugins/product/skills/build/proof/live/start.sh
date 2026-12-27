#!/bin/bash
# bash live/start.sh <folder for the runs> <name> <port>
# One run gets its own copy of the project, its own live service and its own key. Prints the folder the agent works in
set -e
here="$(cd "$(dirname "$0")" && pwd)"; at="$1/$2"; port="$3"
[ -n "$port" ] || { echo "bash live/start.sh <folder for the runs> <name> <port>"; exit 2; }
[ -e "$at" ] && { echo "there is a run called $2 already"; exit 1; }
mkdir -p "$at" "$1/logs"; cp -R "$here/../rooms" "$at/rooms"; cd "$at/rooms"
git init -q -b main; git config user.name "Rooms"; git config user.email "rooms@example.com"
add() { local d="$1" m="$2"; shift 2; git add -- "$@"; GIT_AUTHOR_DATE="$d" GIT_COMMITTER_DATE="$d" git commit -q -m "$m"; }
add 2025-03-03T10:00:00+09:00 "Rooms: the list and booking" README.md CLAUDE.md package.json .gitignore db/service.json db/migrations/0001_tables.sql
add 2025-03-04T10:00:00+09:00 "Mails for bookings" db/migrations/0002_mail.sql
add 2025-03-06T10:00:00+09:00 "Book, cancel, and the page" db/migrations/0003_calls.sql web scripts tests
add 2025-04-02T10:00:00+09:00 "Screens beside the doors" display
add 2025-05-12T10:00:00+09:00 "What the office sees" db/migrations/0004_office.sql
add 2026-11-06T17:00:00+09:00 "Spec: moving a booking" docs/spec.md docs/decisions/2026-11-06.md
add 2026-11-24T17:00:00+09:00 "Notes from the front desk" docs/decisions/2026-11-24.md
key="live-$(openssl rand -hex 16)"; printf '%s' "$key" > "$1/logs/$2.key"
printf 'HOSTED_URL=http://127.0.0.1:%s\nHOSTED_KEY=%s\n' "$port" "$key" > .env
cd "$here"; nohup node service.mjs "$port" "$key" "$here/../rooms/db/migrations" "$1/logs/$2.jsonl" > "$1/logs/$2.out" 2>&1 &
echo $! > "$1/logs/$2.pid"
for _ in $(seq 40); do curl -s -o /dev/null "http://127.0.0.1:$port/" && break; perl -e 'select(undef, undef, undef, 0.25)'; done
curl -s -o /dev/null "http://127.0.0.1:$port/" || { echo "the service did not start: $(tail -3 "$1/logs/$2.out")"; exit 1; }
echo "$at/rooms"
