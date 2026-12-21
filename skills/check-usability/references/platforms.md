Use for: checks that depend on the medium: forms, touch, accessibility that affects everyone, AI and chat interfaces.

## Forms
- One column; labels above fields; fields grouped by meaning; as few fields as the task needs (ask later what can wait).
- Mark the minority: if most fields are required, mark the optional ones.
- Field width hints at the expected length; right keyboard type (email, tel, numeric); `autocomplete` attributes so browsers and password managers fill it.
- Accept any reasonable format (spaces in card or phone numbers, letter case) and normalise; never reject a paste.
- Validate on blur; show success for hard fields (password rules met); on submit keep everything entered.
- Long forms: show steps and progress, save between steps, let the person go back without loss.
- Buttons say the result ("Book class", "Pay 450 TRY"), not "Submit".

## Mobile and touch
| Check | Value |
|---|---|
| Target size | at least 44 × 44 pt (iOS), 48 × 48 dp (Android); 24 × 24 CSS px is the accessibility floor for the web, aim for 44 |
| Gap between targets | at least 8 px; destructive targets further from frequent ones |
| Thumb reach | primary and frequent actions in the lower half; rare and destructive at the top or in a menu |
| Gestures | each one has a visible alternative; no gesture that conflicts with the system edge swipes |
| Keyboard | does not hide the field or the submit button; Return moves to the next field |
| Interruptions | a call, a lock or a switch to email for a code does not lose the state |
| One hand, poor signal | works offline or says it is offline; retries without duplicates |

To measure from a screenshot: `look.py info` for its pixel size; on iPhone screenshots divide px by 3 (most current models) or 2 for points, on Android divide by the density (often 2.625 or 3); state the factor you assumed.

## Accessibility that affects everyone
- Focus order follows the visual order; focus is visible; nothing traps the keyboard.
- Every control has a text name (visible label or accessible name); icons have labels.
- State is not shown by colour alone: add text, icon or shape.
- Errors are announced and linked to their fields.
- Motion can be reduced; nothing flashes more than three times per second.
- Time limits can be extended.
- Text contrast and type size: hand to `review-layout` (it measures them).

## AI and chat interfaces
| Failure | Fix |
|---|---|
| Person does not know what the system can do | state capabilities and limits up front; offer 3–4 example requests; say clearly when a request is out of scope |
| Answer looks equally sure when right and wrong | show uncertainty and sources; distinguish facts from guesses; say "I am not sure" in words |
| Hard to correct | edit the request, regenerate, correct one part without starting over; remember corrections in the session |
| Actions taken without the person seeing them | preview before acting; confirm actions with consequences (send, buy, delete); undo after |
| Empty prompt box | suggestions, recent tasks, a structured option for common jobs |
| Long wait with no sign of progress | stream the answer or show steps; allow stopping |
| Mixed model of memory | say what is remembered and where to change it |

Treat a wrong AI action like any destructive action: rank 1 if it loses data, money or privacy.
