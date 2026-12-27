# Desk timer: interaction

## Controls

| Control | Role | Known from | What shows it before touching |
|---|---|---|---|
| Dial, turned | Changes the minutes | A kitchen timer | The minutes on the screen in front of it |
| Dial, pressed | Starts and pauses | The play button of a speaker | The word under the minutes: *press to start*, *press to pause* |

There is no other control.

## States

| State | From across the room | In the hand | Dial turned | Dial pressed | Way out |
|---|---|---|---|---|---|
| Idle | Ring off | 0, *turn to set* | Sets minutes | Nothing; the word is absent | Turn |
| Set | Ring off | The minutes, *press to start* | Changes minutes | Starts | Turn to 0 |
| Running | Ring lit in proportion | The minutes left, *press to pause* | Changes the minutes left | Pauses | Press |
| Paused | Ring lit, still | The minutes left, *press to start* | Changes minutes | Goes on | Turn to 0 |
| Finished | Whole ring orange, blinking | *Done*, *press to clear* | Sets a new time | Clears | Press |

## Responses

| Event | Carried by | Backed up by | How long | Without sight | Without sound | Made by |
|---|---|---|---|---|---|---|
| Turned | Screen: the minutes | A click felt every minute | While turning | The clicks | The screen | Encoder with detents, controller |
| Pressed | Screen: the word changes | The travel of the dial | At once | The travel | The screen | Encoder switch, controller |
| Finished | Whole ring blinks orange | Two short tones | Until cleared | The tones | The ring | Twelve light sources and their driver, piezo, controller |
| Battery low | The ring turns from orange to red | | Until charged | | | The same light sources |

## At once

Finished comes before battery low. Battery low is shown again after *Done* is cleared.
