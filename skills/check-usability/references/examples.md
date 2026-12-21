Use for: seeing what a strong result looks like and how it leaves the default answer.

## Example 1: cancelling instead of rescheduling in a dental booking app

**Request.** Zahnarztpraxis Neris, a dental practice in Vilnius, 6 treatment rooms, patients book on iPhones. Reception gets "I cancelled by mistake" every week. Screenshot of "My appointments" (1170 x 2532 px, @3x): two buttons side by side, "Reschedule" and "Cancel". Why do patients hit the wrong one?

**Default answer.**
- Make the Cancel button smaller and grey.
- Add a dialog: "Are you sure you want to cancel? Yes / No".
- Add a tooltip and train patients to read before tapping.
Weak: a confirmation people click through, a tooltip that does not exist on touch, nothing about the lost slot.

**Strong answer.**
```
Task and person: move Tuesday 09:30 check-up to Thursday; patient, iPhone, one hand, on the way to work; does it twice a year.
Fix first: (1) Cancel becomes a text link one row below, with a 10 s Undo; (2) the freed slot is held 10 min for the patient.
Problems by consequence:
1. My appointments, "Cancel": same size and row as "Reschedule" (measured: each 510 x 144 px = 170 x 48 pt, gap 30 px = 10 pt), so the thumb lands on either -> constraint, slip (similarity) -> demote and separate: Reschedule keeps the primary style, Cancel moves to a text link under the card.
2. After a slip the slot is released at once and another patient takes it -> conceptual model, slip turns into loss -> hold the slot 10 min; snackbar "Appointment cancelled. Undo".
3. Cancelling inside 24 h of the visit may carry a fee, said nowhere before the tap -> feedback, mistake (knowledge) -> label the link "Cancel (fee applies)" inside the 24 h window.
Works: date and dentist are on the card.
Hypotheses and test with 5 people: script "you cannot come on Tuesday, move to Thursday"; watch for a first tap on Cancel, a pause, a second look at the screen; success = 5 of 5 reach Thursday without a Cancel tap and 5 of 5 restore a cancelled visit in one tap.
Not visible in this material: dialog text, animation, slot timing. Assumptions: @3x, 24 h policy as on the practice site.
```

**Why it is stronger.**
- It uses the real measured buttons (170 x 48 pt, 10 pt apart), not "make it smaller".
- It protects the treatment slot, which the practice loses on a slip.
- It prices the 24-hour rule at the moment of the tap.

## Example 2: abandoned enrolment form, Russian-speaking music school

**Request.** A music school in Bishkek, enrolment form on its site, 12 fields, 7 of 10 started requests abandoned (figure given by the school). Filled in by parents, mostly on phones, +996 numbers, Russian interface.
```
Музыкальная школа «Созвучие»: форма записи ребёнка на пробный урок, 12 полей.
```

**Default answer.**
- Reduce the number of fields.
- Add a progress bar and a "friendly" error: "Please check your input".
- Mark required fields with a red star.
Weak: no field is named, no cause is found, and the advice fits any form.

**Strong answer.**
```
Task and person: записать дочь на пробный урок фортепиано в субботу; мама, телефон в одной руке, в маршрутке, номер +996 555 123 456.
Fix first: проверка поля при выходе из него, ввод номера в любом формате; кнопка «Записаться на субботу, 11:00».
Problems by consequence:
1. «Отправить» при ошибке очищает форму -> constraint, mistake (memory) -> сохранять ввод, фокус на первое поле с ошибкой.
2. Поле «Телефон» отвергает пробелы: «+996 555 123 456» и «0555 123 456» -> constraint -> принимать любой формат, приводить к +996555123456.
3. Ошибка «Неверный формат» вверху экрана, поле не подсвечено -> feedback -> `Введите номер, например +996 555 123 456` под полем, иконка и текст, не только красный.
4. Дата рождения ребёнка свободным текстом -> memory load -> три числовых поля день / месяц / год, цифровая клавиатура.
Works: подписи над полями.
Hypotheses and test with 5 people: сценарий «запишите ребёнка на субботу, номер возьмите с карточки»; смотреть на второй ввод номера и паузу перед «Записаться»; успех = форма с первого раза без правок.
Not visible in this material: время ответа сервера, чтение экрана. Assumptions: 7 из 10 дано школой, других цифр нет.
```

**Why it is stronger.**
- It tests the +996 number formats that parents actually type, with and without the leading zero.
- Error text is in the parent's language with a ready example, not "Invalid input".
- Success is one clean pass, not an invented rate.

## Example 3: AI helper in a field-service app for lift technicians

**Request.** Aufzug Nord, 35 lift technicians in Hamburg, app with an AI helper that can "close job and email service report". A technician closed the wrong job from a machine room. Review the chat screen.

**Default answer.**
- Add "Are you sure?" before every action.
- Add a disclaimer "AI can make mistakes".
Weak: a blanket dialog trains tapping through; a disclaimer does not show which job was touched.

**Strong answer.**
- Rank 1: the helper acts without a preview -> feedback and conceptual model, mistake (rule-based: "latest job" meant a different one) -> show a card "Close job #2041, Elbchaussee 18, lift 2, send service report and 240 EUR invoice to hausverwaltung@..." with buttons "Close and send" and "Change job".
- Rank 1: no way back after the email -> forcing function: report held 5 min with Undo, one-tap "Recall".
- Rank 2: empty prompt box -> three starters: "Close job", "Add part", "Call building manager".
- Test: 5 technicians, script "close the job you just finished", watch for reading the card before tapping; success = 5 of 5 name the address and the lift aloud before confirming.

**Why it is stronger.**
- It names the job, address, lift and amount that the technician must verify in a machine room with gloves on.
- Confirmation only where a report or money leaves the app, so it stays read.

## Tells of a default answer
- "Add a confirmation dialog" with Yes / No buttons.
- "Make the button bigger" with no pixel or point value.
- A tooltip as the fix.
- Error text "Something went wrong" or "Invalid input".
- Conversion or error-rate numbers the client never gave.
- Problems unranked, no loss versus friction.
- The user blamed ("did not read") instead of a design property.
- No test script, only "run usability testing".
