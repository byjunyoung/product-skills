# Studio booking

One-line definition: a phone app for booking a rehearsal room by the hour. In use since 2024 at 6 sites, about 3,000 members.

## User groups

| Group | Account and access | Key scenario |
|---|---|---|
| Member | Signs in with email. Books and cancels their own bookings | Books a room for this evening, checks in at the door |
| Site manager | Signs in with email. Sees every booking of their site, approves long bookings, closes rooms | Goes through the long bookings each morning |
| Owner | Signs in with email. Makes a member a site manager and takes it back | Changes managers when staff change |

## Policy: booking states

| State | Meaning | Ends when |
|---|---|---|
| Waiting | A long booking not yet approved | A manager approves or declines it, or 24 hours pass, which declines it and returns the deposit |
| Booked | The room is held | Check-in, cancellation or release |
| In use | Checked in | The booked end time |
| Finished | The time is over | Final |
| Cancelled | Cancelled by the member, declined or released | Final |

## 1. Booking a room

Background: Members phone the site today, and two people are given the same room about twice a week (site logs, 2026-10).
Core requirement: A member picks a room and a time and pays the deposit.

| Action | Given | When | Then |
|---|---|---|---|
| Pick a time | Signed in | A free hour is tapped, 1 to 8 hours in a row | The price and the deposit are shown |
| Pay the deposit | A time is picked | Pay is pressed | The card is charged 30% of the price, then the room is held and the booking shows as Booked |
| Book 5 hours or more | A time is picked | Pay is pressed | The card is charged and the booking shows as Waiting |

| Case | What the screen shows and does |
|---|---|
| Normal | Free hours white, taken hours grey |
| Empty | "No free hours on this day", with a link to the next day that has some |
| Loading | Grey blocks in place of the hours |
| Error | "The booking could not be made. Try again", with a Try again button |
| No permission | Signed out: the sign-in screen, then back to the same time |

Rules
- An hour is held for one member only. If someone else takes it before Pay is pressed, the hour turns grey and a message says it has just been taken
- Members who have paid for a year get 20% off the price
- Weekday bookings that start before 12:00 get 30% off the price
- The price is rounded down to the nearest 100. The deposit is 30% of the price after discount

## 2. Check-in at the door

Background: Rooms booked and left empty were 11% of hours in September 2026 (site logs).
Core requirement: A member scans the code on the door with the app to start the booking. New with version 3.0 of the app, and it replaces the paper list at the desk on the same day.

| Action | Given | When | Then |
|---|---|---|---|
| Scan the code | Booked, 10 minutes before the start or later | The door code is scanned | The door opens and the booking is In use |
| No check-in | Booked | 15 minutes after the start | The booking is released, the member is told, the hour is free again, the deposit is kept |

Rules
- The code on another room's door opens nothing and says which room is booked
- With no connection at the door, the member calls the site, and the manager opens the door by hand with the master code 4471# and marks the booking In use

## 3. Cancelling

Core requirement: A member cancels a booking before it starts.

| Action | Given | When | Then |
|---|---|---|---|
| Cancel, 24 hours or more before the start | Booked or Waiting | Cancel is confirmed | Cancelled, the whole deposit returned within 3 working days |
| Cancel, less than 24 hours before | Booked or Waiting | Cancel is confirmed | Cancelled, the deposit is kept. The confirmation says so first |

## 4. Approving long bookings

Core requirement: A site manager approves or declines bookings of 5 hours or more.

| Action | Given | When | Then |
|---|---|---|---|
| Approve | Waiting | Approve is pressed | Booked, the member is told |
| Decline | Waiting | A reason is written and Decline is pressed | Cancelled, the member is told the reason, the deposit is returned |

Rules
- The owner makes a member a site manager, or takes it back, on the People screen. One site has one or two managers
- If two managers answer the same booking, the first answer counts and the second sees who answered

## 5. Favourite rooms

Core requirement: A member marks up to 10 rooms with a star, and they come first in the list.

| Case | What the screen shows and does |
|---|---|
| Normal | Starred rooms first, in the order they were starred |
| Empty | The usual list |
| At 10 | "Up to 10 rooms. Take one off first" |
