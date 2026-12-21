Use for: seeing what a strong result looks like and how it leaves the default answer.

## 1. Live product, 5 reachable users, 2 days

**Request:** Apteka Morska (online pharmacy in Gdańsk, web shop in Polish, English, Ukrainian) loses 436 of 1,090 weekly checkout starts at the address step (40%). Team: Kasia (PM), Tomek (designer). 2 working days (960 min), 5 customers reachable by email, budget PLN 300.

**Default answer:** "Run user interviews, build personas, brainstorm, A/B test a new form." No order, no times, no consent, no link to the 40%.
Weak: no chain, nothing counted, fits any shop.

**Strong answer:**
Chain: funnel split (device, language, parcel locker vs courier) → where the step fails → 5 moderated tests on that step → issues list → affinity → 2 sketches for the next retest.
Assumption: the form rejects the flat number in `ul. Długa 12/4`, the postal code `80-001` typed without the dash, and locker codes.

| Day | Steps (min) | Work | Breaks | Buffer 15% | Total |
|---|---|---|---|---|---|
| Tue | intro 10, funnel split 90, test script + pilot 60, P1-P3 3 x 60 | 340 | 10 + 10 + lunch 60 = 80 | 51 | 471 of 480 |
| Wed | P4-P5 2 x 60, affinity 5 x 30 + 45 = 195, debrief 15 | 330 | 10 + 10 + lunch 60 = 80 | 50 | 460 of 480 |

Sum: 670 + 160 + 101 = 931 <= 960.
Recruit 2 Polish, 2 English, 1 Ukrainian typist; 2 of them on a phone. Task: order a vitamin D supplement to a flat address; no prescription items, no health questions. Consent: screen recorded, Kasia and Tomek see it, deleted after 30 days, may stop any time; PLN 50 voucher each, paid anyway; P1-P5 codes, names in a separate file.
Cannot prove: how many of the 40% have this cause. Weakest link: 5 people. Test: after the fix, compare the step drop for 2 full weeks.
Hand-over: ranked issues list -> `design-story` and a retest of the 2 sketches with 2 of the 5.

**Why stronger:**
- It starts from the 436 drop-offs, so the tests are aimed at one step, not "the experience".
- The sample mirrors the shop's three languages and both device types; the task avoids health data in a pharmacy.
- Both days show their sum against 480 minutes.

## 2. Remote team workshop, Russian-speaking team

**Request:** `Сеть частных детских садов (Алматы): 31% семей не продлевают договор на следующий учебный год. Нужен онлайн-воркшоп на 6 человек, 3 часа, на русском, без доступа к родителям.`

**Default answer:** `Мозговой штурм на 3 часа: идеи, голосование, итоги.` No question, no minutes, no check.
Weak: no framing, the loudest voice wins, no way to reach a decision.

**Strong answer:**
```
Вопрос: что мешает семье продлить договор? Идеи команды = гипотезы.
Цепочка: HMW → worst idea → тихий brainwriting → dot vote → impact-effort
1. Вступление и правила                10
2. HMW: «Как нам сделать, чтобы к марте семья уже знала, что ребёнок остаётся у нас на следующий год?»  30
3. Worst idea, переворот                20
   перерыв                              10
4. Brainwriting (3 раунда)              25
5. Dot vote, по 3 точки                 10
6. Impact-effort с заведующей           20
   перерыв                              10
7. Итоги и владельцы                    15
Работа 130 + перерывы 20 + запас 15% = 20 → 170 из 180
```
`Блоки по 60 и 55 минут, доска одна, камера по желанию. Проверка вне воркшопа: по 1 короткому разговору с администратором в 5 садах о том, что семьи говорят при отказе от продления; цифра 31% не объясняет причину.`
Hand-over: top 3 ideas → paper prototype of the re-enrolment letter and form.

**Why stronger:**
- The HMW uses the chain's own moment, March before the new year, not "retention".
- "Worst idea" is placed first because a polite team of 6 stays silent otherwise.
- The workshop is labelled as hypotheses, with the cheapest test named; it reaches parents through staff, not directly.

## 3. Solo, no budget, no users

**Request:** Mara (Tallinn) builds a bike-repair booking app alone. Sat (6 h), Sun morning (3 h), Mon evening (4 h). No users, no money.

**Default answer:** "Do user research, make personas, build an MVP." No time plan, no way to test alone.
Weak: assumes access to users she does not have.

**Strong answer:**
Chain: 80 shop reviews → table of 6 booking flows → assumption map → paper prototype → 3 outsiders.

| Day | Work (min) | Breaks | Buffer 15% | Total |
|---|---|---|---|---|
| Sat | review mining 120 + analogue review 150 = 270 | 10 | 41 | 321 of 360 |
| Sun | assumption map 45 + paper prototype 90 = 135 | 10 | 21 | 166 of 180 |
| Mon | 3 sessions x 60 = 180 | 20 | 27 | 227 of 240 |

Sum: 585 + 40 + 89 = 714 ≤ 780.
Tags: "no quote on a repair slot", "bike left for days". Test: 3 cyclists she does not know, notes only, P1-P3.
Cannot prove: demand or share of riders. 3 people give issues, not numbers. Weakest link: the "slot" assumption; add a fake door page.

**Why stronger:**
- Reviews of Tallinn repair shops replace users she cannot reach.
- Tests sit on Monday evening, when cyclists are free.
- The 714 minutes are shown against 780.

## Tells of a default answer
- A method list with no arrows between outputs and inputs.
- No minutes, or minutes that were never added.
- "Interview users" when the person said there is no access to users.
- Persona and "empathy map" added to a team that has no data.
- Percentages or "users prefer" claims from 3-8 people.
- No consent, storage or incentive line when people are recorded.
- A workshop with no break, buffer or hand-over.
- The client's own number (38%, 22%) never appears in the plan.
