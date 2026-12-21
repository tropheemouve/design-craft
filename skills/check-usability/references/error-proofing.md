Use for: choosing a fix that prevents or absorbs an error, and writing error messages.

## Toolbox, in order of preference

| Tool | Use when | How |
|---|---|---|
| Remove the cause | the error comes from a needless step or choice | delete the step, merge screens, decide for the person |
| Constraint | invalid input or order is possible | offer only valid options; date picker over free text; input masks; disable what cannot apply now and say why |
| Forcing function | a step must not be skipped or must come first | cannot leave without saving; card returned before cash; the action stays locked until a required field is filled |
| Sensible default | most people choose the same | preselect the common and safe option; never preselect paid add-ons or broad consent |
| Asymmetry | a dangerous action sits near a common one | common action large, primary, in the thumb zone; dangerous one smaller, secondary or text style, apart, often one level deeper |
| Inline check | input can be wrong | validate when the field loses focus, not on each keystroke and not only on submit; accept many formats and normalise |
| Undo | the action is destructive but common | do it at once, show a snackbar with Undo for 5–10 s, keep the object recoverable (trash, 30 days, hold the slot) |
| Specific confirmation | undo is impossible (payment sent, account deleted) | name the object and the consequence; the button says the action ("Delete 3 photos"), not "Yes"; for severe cases type the name |
| Preserve work | failure or interruption loses input | autosave drafts; keep fields on error; restore after timeout or crash |
| Easy detection | errors will still happen | show the result and state plainly; send a summary with a one-tap reverse link |

Undo beats confirmation: confirmation dialogs become a habit and are clicked through; undo works after the slip has happened. Use confirmation only where undo cannot exist, and keep it rare so it still gets read.

A confirmation is not protection when: it appears on every action; buttons are "Yes / No" or "OK / Cancel"; the dangerous answer is the default or the primary style; it does not name what will be lost.

## Making dangerous harder, common easier
- Distance: at least one target width or 16 px between a destructive control and the main one; different rows or screens is better.
- Weight: one primary action per screen; destructive actions use secondary or text style plus a red label, not a large red filled button.
- Depth: rare destructive actions go behind a menu or a second screen.
- Order: platform order for dialog buttons; the safe choice where the thumb lands.

## Error messages

Three parts: what happened, why (if known and useful), what to do now. In the person's words, next to the field or action that caused it.

| Bad | Good |
|---|---|
| Error 403 | You are signed out. Sign in again; your draft is saved. |
| Invalid input | Enter the date as 14.03.2026. |
| Something went wrong | Payment did not go through: the bank declined the card. Try another card or call your bank. Nothing was charged. |

Rules: no blame ("you entered wrongly"); no codes alone (add a code only for support, after the text); say whether money or data were affected; keep the input; offer the action as a button; do not use red alone to signal the error (add an icon and text); announce it to screen readers (live region) and move focus to the first error on submit.
