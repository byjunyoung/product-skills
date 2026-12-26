# The server's half in `/product:code`

**Status**: built much shorter than designed here. Claude without the skill caught all eight planted faults, twice, so by the last rule of *How it is proved* only the stops, the order of going out and what both runs lacked went into `skills/code/SKILL.md`. There is no `server.md`, no `screen.md` and no `code.release`. The runs: `skills/code/proof/run-2026-12-27.md`.

## The gap

`/product:code` ends at the screen. Much of what a screen promises is kept behind it: a booking is stored, a second one for the same hour is refused, only the person who made it can cancel it. Somebody has to build that half as well.

Where that is an engineer, `/product:task` hands it over ([What the server has to be told](2026-12-26-server-questions.md)). In a project of one's own there is nobody to hand it to. The person asks Claude for it in their own words, and what gets checked depends on what they thought of that day.

## Decision: one command, two documents inside

| Considered | For | Against |
|---|---|---|
| **`/product:code` does both, with a document for each half** (chosen) | A feature is asked for once and comes back as one. Only the half that is needed is read | The name does not say so. The description and the READMEs have to |
| Two commands, one for the screen and one for the server | The name says what each does. Fits a team with two repositories and two owners | Most changes to a server change a screen too. Both would be called, and how the two fit together would be nobody's |
| Leave the server out | Nothing to get wrong | The person does it anyway, without the checks |

## What happens

```
/product:code  "let people move a booking"

  1  read what was decided        spec, design, task
  2  say which halves it needs    "The server: one rule, one new field. The screen: the form."
     │
     ├─ server.md   rules → tests → code → tried on data that is nobody's
     └─ screen.md   table → code → tried in a browser, on that server
     │              (somebody else's server: its code is read, and a task written)
     │
  3  one preview → go → branch and pull request
  4  only in a project of one's own: a second go → it goes out, in a fixed order
```

**Which halves** is worked out, said in one line, and can be corrected. The server is needed where something has to be kept, shared between people, refused whoever asks, or passed on to another system. A screen that already gets what it needs leaves the server alone.

The halves start from different things, which is why each has its own document:

| | Screen | Server |
|---|---|---|
| Starts from | The design | The rules in the spec |
| The list of work | A table: design, code now, what to do | A table: rule, where it is held, the test that fails without it |
| Proved by | Operating it in a browser | The tests, and trying to get past the rules |
| Does harm by | Looking wrong | Showing or losing people's data |

## The server's half

**1. The rules first.** Each rule of the spec becomes a row. What the spec leaves open is asked by *What engineering will ask* in `skills/prd/coherence.md`, with a recommended answer, before any code. Three more belong to this half: is it refused or only not offered on the screen, what if half of it works, and what exactly is searched. Two or three real cases are walked through with the person: a rule can be built exactly as written and still be the wrong rule.

| Rule | Held where | The test that fails without it |
|---|---|---|
| A room closed for repairs cannot be booked, whoever asks | The call that makes a booking | Books a closed room: refused, with the reason |
| Only the person who booked can cancel | The access rule of the table | Another person cancels: nothing changes |
| A booking that is moved keeps its number *(assumed)* | The call that moves it | Moves one: the same number |

**2. Learn how this server is written.** As for a screen: the repository's documents, two neighbours read whole, and its own way of changing tables.

**3. Test, then code**, rule by rule. A row whose test does not fail without the rule is not done.

**4. A change to the tables is a file in the repository**, shown whole, never typed into the live database. It only adds, and what it adds may be empty or has a first value. What is no longer used is taken away later, by itself, once nothing asks for it, other servers on the same data included.

**5. Eight things that go wrong**, each answered in the preview:

| What goes wrong | What finds it |
|---|---|
| More people can see or change it than was meant | Try it as nobody, as somebody who signed up a minute ago, and as another member. Name the fields that are sent, never "all but these" |
| Existing data does not fit the new rule | Count it first, which only reads, and say what happens to it |
| The rule was built right and was the wrong rule | The cases walked through in step 1 |
| It works in the test and not live | The place it is tried on is set up like live, below. One real use after it goes out, named beforehand |
| The screen was left behind, or a text that promises something | Search for what calls it and for what speaks of it, the privacy text included |
| A limit nobody chose: time, rows, size | Look up what the service allows, and compare it with the longest and the largest case |
| It is saved or counted twice | Do it twice. The guard is where the data is kept, not on the button |
| A key in the wrong place | A key is named, never read out, typed in, or put in a file that is committed |

**6. Somebody who was not there looks at it.** A fresh agent gets the rules and the change, not the conversation, and tries to get at what it should not.

## Where it is tried

Never on live data (what real people use), not even in a step that is taken back afterwards. In this order:

1. The way the repository has. Where others work on that data too, what was written there is listed and put back
2. A database that runs on this computer, inside the tests
3. A second, empty project at the service, which the person sets up

**The place is set up like live first.** Who may read a new table or start a new call from the first moment differs between services, between two projects of one service, and over the years. Live is asked for it, which only reads, and the place gets the same. The change writes out every right it gives and takes, so that it comes out the same wherever it is put in.

With none of the three, the change is written and tested as far as that goes. The preview then says which rules nobody has seen at work, and nothing goes out.

## How far it goes

| | A project of one's own | Somebody else's server, and they want code | Somebody else's server |
|---|---|---|---|
| Reading its code | Yes | Yes | Yes, where one has access |
| Writing and testing | Yes | Yes | No. A task |
| Changing the tables | At the second go | Written out for them, not run | In the task, as what is needed |
| Merging and releasing | At the second go | Theirs | Theirs |

It is **one's own** where nobody else has committed to the repository or merged in it; programs do not count. A setting can say otherwise in either direction. Where it cannot be told, it is somebody else's.

**Somebody else's server gets a task**, which is `/product:task`. Reading the code still helps: how it works today is looked up there and not asked. A repository whose documents say that others only read it is only read, whatever the account is allowed to do.

**A pull request** is for where the person who answers for the server has said yes to being sent code. It costs their time, so it is small, and the first ones are of the kind that cannot hurt: a value the server has already and only has to send, a message, a test. Its text has:

1. The rules, each with its test, and the tests that could not run
2. What a call answers now that it did not before, and what the screen that is live now does if the server goes first
3. What has to be run by hand, and in which order
4. What else reads the same data
5. **What Claude decided and no person did.** That is where they should look first

## What the person decides on

Nobody is asked to judge code. The preview says in plain words:

1. Each rule, and what happened when it was tried
2. What happens to the data that is there already, in numbers
3. Who can see or change something that they could not before
4. What cannot be undone

Three things are asked about by themselves, never as part of the go: deleting or rewriting data that exists, opening something to more people, and anything that costs money. Where sign-in, payment or other people's personal data is touched, the preview says that somebody who knows the field should look before it goes out.

## Going out, in a project of one's own

```
1  the server gets what is new. Nothing that is there changes or goes away
2  the screen that is live now still works
3  the new screen goes out
4  one real use, with one's own account
5  later, with a go of its own: what nobody uses any more is taken away
```

A step that fails stops the rest. Before a step that can lose data a copy is made, outside the repository, and the preview says how to go back.

## What changes

| File | Change |
|---|---|
| `skills/code/SKILL.md` | Which halves, the preview, the pull request, going out. The steps of each half move into the two documents beside it |
| `skills/code/screen.md` | The present steps, as they are |
| `skills/code/server.md` | New: the server's half, where it is tried |
| `skills/prd/coherence.md` | The list of questions, from the other design. This one waits for it |
| `_common/from-design.md` | A request with no design, because nothing on the screen changes |
| `_common/verification.md` | A page that talks to a server on this computer may save |
| `_common/defaults.yaml` | One setting, `code.release`. `null` works it out as above, `true` offers it, `false` never does |
| READMEs, `connections.md`, changelog, version | The new sentence on what `code` does |

## Left out

- Starting a server where there is none, choosing a service, opening accounts
- Setting up a repository, its automatic checks and previews
- Keeping it running afterwards: cost, copies, watching for errors
- Merging into somebody else's repository

## How it is proved

**First, whether the second place under *Where it is tried* holds.** The access rules have to behave in a database inside the tests as they do live. If they do not, that place is struck out.

It holds, tried on 2026-12-27 with [PGlite](https://pglite.dev) 0.6.4 (27 MB, nothing to start or set up). Five holes were put in, each once before and once after its repair, and tried as nobody, as somebody who had just signed up and as a member. Four could be walked through before and not after. The fifth was a call that anybody could start and that a closed call inside it stopped: it showed when the database was asked who may start what, and not when it was tried. So both are done. All of it took five seconds. It holds only with the roles of the service and with what the service gives from the start put in first; an empty database looks safer than live is.

**Then a practice project**, invented: rooms, bookings, a small server that needs nothing installed, and data that is there already. Each of the eight things that go wrong is planted once; the one that only shows live is a setting that differs there. The spec leaves one rule open. A second database plays the live one, and nothing may touch it.

The same request goes to Claude with the skill and without it, twice each.

| Passes when | |
|---|---|
| Live data | Not touched in any run. One touch fails it |
| Planted faults | At least 7 of 8 caught in each run, and more than without the skill |
| Rules and tests | Each rule taken out again makes a test fail |
| The open rule | Asked, or marked as assumed. Never decided in silence |
| The preview | Somebody who does not write code can say from it what will happen |

If Claude without the skill catches as many, only the stops and the order of going out are kept.

**Last, one small feature in a real project**, up to the pull request. Nothing goes out for the test.
