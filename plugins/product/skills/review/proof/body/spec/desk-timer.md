---
product: Desk timer
---
# Desk timer

## Requirements

### Sessions

<a id="entry-1"></a>
#### 1. Setting and starting a session

| Action | Given | When | Then |
|---|---|---|---|
| Turn the dial | No session runs | 1 to 60 minutes | Body: the screen shows the minutes |
| Press the dial | Minutes are set | At once | Body: the session starts. Screen: the app shows it running |
| Press the dial | A session runs | At once | Body: the session pauses. Screen: the app shows it paused |

<a id="entry-2"></a>
#### 2. The end of a session

| Action | Given | When | Then |
|---|---|---|---|
| The time runs out | A session runs | 0 minutes left | Body: the person is told. Screen: the session is in the list |
| The time runs out | The person has left the room | After 5 minutes | The person is told a second time |

<a id="entry-3"></a>
#### 3. Low battery

| Action | Given | When | Then |
|---|---|---|---|
| The battery runs down | Any time | Below 10 % | Body: the person is told. Screen: the app shows the level |
