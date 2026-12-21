Use for: matching what you see to a known failing pattern and its fix.

| Pattern | Why it fails | Fix |
|---|---|---|
| Destructive action beside the main one | similarity slip: same size and place, the hand lands on either | move it apart, demote it to secondary or text style, put it one level deeper; add undo |
| Destructive action styled as primary (large, red, filled) | the eye and thumb go to the strongest element first | the action the person came for gets the primary style; red marks danger only in the label |
| Confirmation fatigue | a dialog on every action is dismissed by habit, including the one that matters | undo for reversible actions; confirmation only for irreversible ones, naming the object and the loss |
| "Are you sure? Yes / No" | the buttons do not say what happens; Yes is pressed on autopilot | verb buttons: "Cancel booking" / "Keep booking"; the safe one visually primary |
| Hidden gestures (swipe to delete, long press, shake) | no signifier; found by accident, triggered by accident | every gesture has a visible alternative (button, menu item); destructive swipes need undo |
| Mode errors (edit vs view, caps lock, selection mode) | the same input does different things in states the person does not notice | avoid modes; if needed, show the mode where the eyes are and exit it on obvious triggers |
| Silent failure | action fails with no message; person assumes success | report failure at the point of action with what to do; retry automatically where safe |
| Silent success | nothing changes; person repeats the action (double order, double send) | visible state change at once; disable the button while processing; make the server reject duplicates |
| Form validation only on submit | errors found late, all at once, far from their fields; often input wiped | check each field on blur; keep input; on submit, move focus to the first error and list errors at top with links |
| Ambiguous icons | only a few icons are universal (search, home, close, share is contested); the rest are guessed | label icons, at least on first use and in navigation; tooltips do not exist on touch |
| Disabled button without a reason | person cannot tell what is missing | keep the button active and explain on tap what is missing, or show the missing items next to it |
| Placeholder as label | label vanishes when typing; low contrast; fields look filled | persistent label above the field; placeholder only for an example format |
| Irreversible result sent by email only | feedback arrives late and away from the action; recovery is impossible by then | show the result on screen with a reverse action; the email repeats it with a link to undo |
| Released resource on cancel (seat, slot, username) | a slip turns into a loss when the resource is given away at once | hold it for a grace period; let the person restore it in one tap |
| Reset or clear beside submit | similarity slip wipes the whole form | remove reset; if needed, put it far away with undo |
| Cancel that means two things | "Cancel" closes a dialog and also cancels an order | name actions by their effect: "Close", "Cancel order", "Go back" |
| Infinite or blocking spinner | person cannot tell stuck from slow; leaves or retries | progress with estimate over 10 s; timeout with a message and a retry; keep the work |
| Settings that apply silently or need a hidden Save | person leaves thinking it saved, or saved by accident | apply immediately with visible confirmation, or a sticky Save with an unsaved-changes guard |
| Session timeout that discards input | memory lapse plus loss | warn before expiry with a way to extend; autosave; restore after sign-in |
| Dark patterns (preselected add-ons, hard-to-find cancel) | the design creates the error on purpose; trust and legal risk | flag as rank 1; propose the honest version |

When none fits, describe the step, the failure type and the slip or mistake from `walkthrough.md`, and invent the fix from the toolbox.
