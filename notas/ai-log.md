# AI working log

Tool: Claude Code (model Claude Opus 5.6) in VS Code. I write to it in Spanish. Each entry has the context of the prompt, the prompt exactly as I typed it, an English translation, and what the AI did.

## 1. Understand the brief and set up the project (2026-12-31)

**Context**

- 10:58, first conversation. Nothing open in the editor.
- Start of the project. The folder held only the brief, the zip we were sent and the unpacked repository.

**Prompt**

> Este es un repositorio donde vamos a hacer un desafío.
> Por ende tenemos que hacer el máximo esfuerzo para que salga bien. Y además debes entender cada cambio y al entender la consigna y entender cada código y cada decisión. Entonces quiero que prepares el skills y el entorno para que recuerdes esto en todo momento. En el html de la raid esta la consigna. Quiero que me la expliques con cada detalle

**Translation**

> This is a repository where we are going to do a challenge. So we have to make every effort for it to turn out well. You also have to understand every change, the brief, all the code and every decision. So I want you to set up the skills and the environment so that you remember this at all times. The brief is in the HTML file at the root. I want you to explain it to me in full detail.

**What the AI did**

- Read the brief and every file in the repository, then ran the existing tests (3 pass) and `scripts/replay.py` on the untouched code. Both reported problems reproduce: F-2005, F-2006 and F-2007 are filed for NG-07, and the portal ends up with two disputes for F-2003.
- Found an item that neither report mentions. F-2008 is also filed, because its account (NG-09) is missing from `accounts.json` and the code treats a missing account as on.
- Simulated some tempting fixes on a separate copy. Two results matter for later. Checking the portal only after a timeout makes the replay look right but still duplicates an item that an earlier run lost track of. A 7-day stale-data limit makes the F-2003 duplicate disappear from the replay even with the bug still in the code.
- Wrote the rules of the brief into `CLAUDE.md`, which the AI reads at the start of every session, together with a working protocol and a list of open questions. Blocked its own edits to `portal.py` and `models.py`.
- Changed nothing inside `dispute-queue/`.

**My note: what I kept, changed or overrode, and why**

_Pending. I write this part myself._

## 2. How to install Python and pytest on a Mac (2026-12-31)

**Context**

- 11:17, second conversation. Nothing open in the editor.
- Minutes after the answer to prompt 1. That answer said this Mac had no `python` command and no pytest, and that the AI had created a virtual environment for them.

**Prompt**

> como instalo python y pytest en mac

**Translation**

> how do I install python and pytest on mac

**What the AI did**

- Checked the machine: Python 3.14.6 (Homebrew) and pytest 9.2.0 (in the project's `.venv/`) were already installed, so nothing was installed.
- Explained how to run the tests, and how to repeat the setup on another Mac.
- Changed nothing inside `dispute-queue/`.

**My note: what I kept, changed or overrode, and why**

_Pending. I write this part myself._

## 3. What each file in dispute-queue contains (2026-12-31)

**Context**

- 11:25, third conversation. Lines 34 to 38 of `dispute_queue/service.py` were selected in the editor: the block that reports `RETRY_LATER`.
- Nothing inside `dispute-queue/` had changed yet.

**Prompt**

> Quiero que me expliques que trae cada archivos de dispute-queue

**Translation**

> I want you to explain what each file in dispute-queue contains

**What the AI did**

- Read every file in `dispute-queue/`, ran the tests and `scripts/replay.py` on the untouched code, and explained in Spanish what each file does and where the known problems sit.
- Changed nothing inside `dispute-queue/`.

**My note: what I kept, changed or overrode, and why**

_Pending. I write this part myself._

## 4. How RETRY_LATER works, how to fix it, and what the current tests cover (2026-12-31)

**Context**

- 12:11, same conversation as prompt 3. `data/accounts.json` was open in the editor.
- It follows the explanation of each file, which ended with practice questions. One of them asked why `RETRY_LATER` is not enough to know whether a dispute went in.

**Prompt**

> Explicame lo de retry later donde esta como funciona, y como se arregla
>
> y explicame los tests que hay ahora

**Translation**

> Explain the retry later thing to me: where it is, how it works, and how it gets fixed. And explain the tests that are there now.

**What the AI did**

- Explained in Spanish where `RETRY_LATER` is produced, why it leads to duplicate disputes, and what each of the three existing tests checks and misses.
- Tried two possible fixes on a separate copy: asking the portal before every filing, and asking it only after a timeout. Explained the difference and recommended the first.
- Changed nothing inside `dispute-queue/`. The fix is not applied yet.

**My note: what I kept, changed or overrode, and why**

_Pending. I write this part myself._

## 5. Do not invent anything, help with the tests, keep a record of them (2026-12-31)

**Context**

- 12:40, back in the first conversation. `data/items_fernhill.csv` was open in the editor.
- The AI had written its own suggested values into the decisions file for almost every open question. It had also offered to write the failing tests before the fix, and to commit the original code.
- The repository still had only the 3 original tests, and nothing was fixed.

**Prompt**

> Bueno, como ya puedes ver en la consigna, no debes inventar nada. Si algo no está claro, es preferible no presentar el reclamo que a presentarlo. Es decir, es mejor los falsos negativos que los falsos positivos. Además debes ayudarme con los tests. Debes llevar el registro de cómo estaban al principio y qué modificaciones hicimos.

**Translation**

> Well, as you can already see in the brief, you must not invent anything. If something is not clear, it is better not to file the claim than to file it. In other words, false negatives are better than false positives. You must also help me with the tests. You must keep a record of how they were at the beginning and what changes we made.

**What the AI did**

- Removed the values it had suggested for details the brief leaves open: limits in days, an outcome name and a ranking. The decisions file now shows only the question, what the brief says and why the answer matters. Added this instruction to the project rules.
- Wrote tests for Report A and Report B in two new files and left the original test file untouched. On the original code, 16 of the 24 tests fail, all because of the behaviour in the two reports. Of the new tests, 5 pass already. They are there to catch a fix that goes too far.
- Checked the tests on separate copies of the code. A correct fix passes all 24, and each of 8 wrong fixes fails at least one.
- Wrote `tests-log.md`, with the tests as we received them and every change since.
- Wrote no tests for anything the brief leaves open, and did not fix `service.py` yet.

**My note: what I kept, changed or overrode, and why**

_Pending. I write this part myself._

## 6. These notes are part of what we submit, and every prompt is saved with its context (2026-12-31)

**Context**

- 12:41, same conversation, sent while the AI was still working on prompt 5.
- It responds to a warning in the AI's first answer: that `git add .` would also upload the brief, the zip and "my notes", meaning the files the AI had written.

**Prompt**

> Además, las notas que vamos a subir son esas notas de las que hablas, que decís que son tus notas. Además, recordá que tenemos que anotar todos los prompts que te pase, así que hacer un skill para guardar eso. Y que guarde también el contexto de prompt.

**Translation**

> Also, the notes we are going to upload are those notes you talk about, the ones you say are your notes. Also, remember that we have to write down every prompt I give you, so make a skill to save that. And it should save the context of the prompt too.

**What the AI did**

- Created a skill, `guardar-prompt`, that keeps this log. It includes a script that reads the conversations saved for this project and shows which prompts are missing here, with the time and what was open in the editor.
- Added the context to the four earlier entries, taken from those saved conversations.
- Rewrote the decisions file in English, because it is now part of what we submit.

**My note: what I kept, changed or overrode, and why**

_Pending. I write this part myself._

## 7. Explain the brief so that it sticks (2026-12-31)

**Context**

- 13:08, same conversation as prompts 3 and 4. `dispute-queue/data/items_fernhill.csv` was open in the editor.
- Both reported problems were reproduced and had tests written. `service.py` was not fixed yet and the questions had not been sent.

**Prompt**

> quiero que me expliques la consigna para que se me quede en la mente

**Translation**

> I want you to explain the brief to me so that it sticks in my mind

**What the AI did**

- Read the brief again and explained it in Spanish as one main idea, a short story and a summary to memorise, with questions to practise.
- Corrected its own answer to prompt 3, where it had described a "shortage" in terms the brief does not use.
- Changed nothing inside `dispute-queue/`.

**My note: what I kept, changed or overrode, and why**

_Pending. I write this part myself._

## 8. Commit and push, and is it too heavy to ask the portal about every item? (2026-12-31)

**Context**

- 13:41, back in the first conversation. Nothing open in the editor.
- The AI had just asked whether to make two commits: the original code first, then the new tests. For Report B it had recommended asking the portal before every filing, and not only after a timeout (prompt 4). Neither report was fixed yet.

**Prompt**

> sí, hacé los dos commits locales y push.
>
>
> Preguntar por cada ítem si ya está en el portal cada vez que ocurre un timeout. ¿No sería una medida pesada cuando tengamos muchísimos ítems cargados? ¿O te parece que es la respuesta más eficiente? Es solo una consulta de diagnóstico. Quiero que me des tu análisis. No quiero que agregues código todavía.

**Translation**

> Yes, make the two local commits and push.
>
> Asking, for every item, whether it is already in the portal each time a timeout happens. Wouldn't that be a heavy measure when we have a huge number of items loaded? Or do you think it is the most efficient answer? This is only a diagnostic question. I want you to give me your analysis. I don't want you to add code yet.

**What the AI did**

- Made the two commits on a new branch, `part-1`, and pushed it. `eb5af1c` is identical to the zip we were sent, and its 3 tests pass. On `9f8d112`, 16 of the 24 tests fail, as expected before the fix.
- Counted the calls to the portal in a throwaway simulation, outside the repository. In a made-up night with 10,000 items loaded, 500 of them to be filed and 5 timeouts, asking before every filing takes 500 lookups and asking only after a timeout takes 5. Asking only after a timeout still files twice an item that a previous run lost track of.
- Recommended asking before every filing. It costs more, but it is the only one of the two that meets the rule in the brief. The decision is still open.
- Added a question about volume and portal limits to the open questions, because the brief does not give those numbers.
- Added no code.

**My note: what I kept, changed or overrode, and why**

_Pending. I write this part myself._

## 9. Upload the notes (2026-12-31)

**Context**

- 13:59, same conversation as prompt 8. `dispute-queue/dispute_queue/service.py` was open in the editor.
- It answers the AI's question: whether to upload the `notas/` folder to `part-1` too, knowing that the repository is public.

**Prompt**

> sí, subí también las notas

**Translation**

> yes, upload the notes too

**What the AI did**

- Read the three files in `notas/` again before publishing them, and found a mistake of its own. The test log said that all 3 original tests will need a change for the stale-data rule. It checked on a separate copy and only 2 will: the third one uses an account that is off, and account off beats stale data.
- Made two other sentences more exact: the source of the rule behind one test, and why question 5 matters.
- Committed the folder to `part-1` and pushed it. Added no code.

**My note: what I kept, changed or overrode, and why**

_Pending. I write this part myself._

## 10. Fix Report A and Report B, and treat the notes as drafts (2026-12-31)

**Context**

- 14:10, same conversation as prompt 9. Nothing open in the editor.
- The AI had asked whether to fix Report A now. It had also listed what was waiting for me: my notes in this log, sending the questions, and the decision on Report B.
- The last part of the prompt is pasted. It comes from the AI's own answer to prompt 4, where it explained how to fix Report B.

**Prompt**

> Sí, a ver, la nota que vamos a subir la voy a verificar al final, pero voy a andar haciéndome un boceto. Y lo mismo con los prompts de la IA. O sea, la idea es que vayamos teniendo un formato pero eso lo voy a corregir después y voy a moldear para que quede bien. Y que demuestre que sé trabajar con IA. No le voy a poner todos los micro prompts q te mando
>
> Se consulta find_disputes justo antes de presentar:
>
> ```python
> existing = portal.find_disputes(item.item_id)
> if existing:
>     item.status = "FILED"
>     item.dispute_id = existing[0]
>     outcomes.append(Outcome(item.item_id, "FILED", existing[0]))
>     continue
> ```
>
> El try/except queda igual. Si el portal ya tiene el reclamo, se guarda ese número y no se presenta otro.

**Translation**

> Yes. So, the note we are going to upload I will check at the end, but I will be making myself a draft as we go. The same with the AI prompts. I mean, the idea is that we keep a format going, but I will correct it later and shape it so that it turns out well. And so that it shows that I know how to work with AI. I am not going to put in all the micro prompts I send you.
>
> find_disputes is called right before filing: (code above). The try/except stays the same. If the portal already has the dispute, that number is saved and no other one is filed.

**What the AI did**

- Took the "yes" as the go-ahead for Report A, and the pasted text as the decision on Report B. Fixed them one at a time in `service.py`.
- Report A: an account is on only with the boolean `true` or the text `"true"`. Its 14 tests passed and only the tests for Report B kept failing. In the replay, F-2005, F-2006, F-2007 and F-2008 are skipped on both nights.
- Report B: first wrote a test for what to report when the portal already has the item, and saw it fail. Then added the pasted code right before filing. All 25 tests pass. In the replay, F-2003 ends with one dispute and F-2012 is still filed.
- Ran the same 25 tests on the original code: 17 fail. Checked that `portal.py`, `models.py`, `loaders.py` and the data are still identical to the zip.
- Wrote down the two decisions as our own, because the brief does not say what to report in that case and the question is still open.
- Prepared a format for the operations note, and changed its own rules so that this log and that note are drafts for me to correct and cut.

**My note: what I kept, changed or overrode, and why**

_Pending. I write this part myself._

## 11. Show the changes, draw both flows, and explain the dispute number (2026-12-31)

**Context**

- 14:26, same conversation as prompt 10. `dispute-queue/data/items_fernhill.csv` was open in the editor.
- Both reports were fixed but not committed yet. The AI's last answer named the option we discarded for Report B, asking the portal only after a timeout. It also said that an item can show as `FILED` with a dispute number from an earlier night.

**Prompt**

> Mostrame las modificaciones realizadas en el codigo
> Tambien hace un gráfico con la alternativa descartada de preguntar después de un timeout ¿como fluiria un caso?. Y cómo funciona ahora con el fragmento que añadimos también en gráfico. Hacerlo con Mermaid, Obsidian, lo que sea.
>
> No, comprendí bien. Lo de que un ítem puede figurar filled con un número de la noche anterior. ¿Qué sería ese número?

**Translation**

> Show me the changes made in the code.
> Also make a diagram of the option we discarded, asking after a timeout. How would a case flow? And how it works now with the piece we added, also as a diagram. Do it with Mermaid, Obsidian, whatever.
>
> I did not quite understand the part about an item showing as FILED with a number from the night before. What would that number be?

**What the AI did**

- Showed the changes in `service.py`, one block per report.
- Drew two Mermaid diagrams that follow the same two cases, one for the discarded option and one for the code as it is now. Ran each case first, so that the diagrams show what really happens. They are in my own study notes, which are not part of what we submit.
- Explained that the number is the one the portal gives a dispute when it accepts it, using F-2003 as the example.
- Changed no code.

**My note: what I kept, changed or overrode, and why**

_Pending. I write this part myself._

## 12. Commit both fixes and push (2026-12-31)

**Context**

- 14:43, same conversation as prompt 11. My study notes with the two diagrams were open in the editor.
- It answers the AI's question: whether to make two commits, one per report, and push them to `part-1`, leaving the notes out until I review them.

**Prompt**

> sí, hacé los dos commits y push

**Translation**

> yes, make the two commits and push

**What the AI did**

- Report A, `50a8098`: only the fix, because its tests were already in `9f8d112`. At that point 22 tests pass and the 2 for Report B still fail, as expected.
- Report B, `10be794`: the fix and its new test. All 25 tests pass.
- Tested each version on a separate copy before committing it. After the push, checked that the branch on GitHub has the same code, that its 25 tests pass, and that `portal.py`, `models.py`, `loaders.py` and the data are identical to the zip.
- Left the changes in the notes out of both commits.

**My note: what I kept, changed or overrode, and why**

_Pending. I write this part myself._

## 13. The questions are sent, and a reminder of the earlier proposals (2026-12-31)

**Context**

- 14:47, same conversation as prompt 12. Nothing open in the editor.
- The AI had offered to draft the email with the open questions. I had already sent it.
- "The old MD" is the first version of `decisiones.md`. The AI had written its own suggested values there, and removed them after prompt 2, where I asked it not to invent anything.

**Prompt**

> Al correo con las preguntas ya lo mandé, pero le puse que estábamos sobre la hora, que le mando las preguntas, pero si no me contestaba iba a continuar con la información que ya tenemos y las decisiones tomadas por mí y las decisiones propuestas del MDS viejo, que me la puedes recordar. Y bueno, obviamente de cuidar los falsos positivos y preferir los falsos negativos. Con eso me refiero a que mejor no presentar algo, aunque haya que presentarlo si no estamos seguros.

**Translation**

> I already sent the email with the questions, but I wrote that we were short of time, that I was sending the questions, but that if they did not answer I would go on with the information we already have, the decisions I made and the proposed decisions from the old MD, which you can remind me of. And, of course, taking care of false positives and preferring false negatives. By that I mean that it is better not to file something, even if it should be filed, when we are not sure.

**What the AI did**

- Found the earlier proposals in the conversation history, because that version of the file was never committed.
- Tried them on the sample data, in a throwaway copy. With all of them in place only F-2001 is filed. F-2003, F-2004 and F-2012 are held for old data, and F-2002 and F-2011 for waiting too long.
- Pointed out what I should look at before taking them as my own decisions. Data of exactly 7 days still files. The brief gives no number of days for waiting, so the 30 is ours, and on the sample data any limit from 13 to 43 days gives the same result. The second half of question 6 never had a proposal.
- Wrote down that the questions were sent, and corrected a sentence in question 1 about what happens with a limit of 8 days.
- Changed no code. Asked me to confirm the decisions first.

**My note: what I kept, changed or overrode, and why**

_Pending. I write this part myself._

## 14. Which questions, and why only one of the 12 items would be filed (2026-12-31)

**Context**

- 15:51, same conversation as prompt 13. `dispute-queue/data/items_fernhill.csv` was open in the editor.
- The AI had listed the earlier proposals by question number, without saying that the numbers come from the list of open questions in `decisiones.md`. It had also said that, with all the proposals in place, only F-2001 would be filed.

**Prompt**

> ¿Cuál sería la pregunta 9? O sea, ¿de qué preguntas me estás hablando vos? Y además, explícame qué pasa con los 12 ítems. O sea, ¿por qué solo queda por qué solo quedaría uno como filled?

**Translation**

> What would question 9 be? I mean, which questions are you talking about? And also, explain to me what happens with the 12 items. I mean, why would only one end up as filed?

**What the AI did**

- Listed the 9 open questions in plain Spanish and explained question 9, which came from my doubt about volume in prompt 8. Asked me to check them against the ones I sent.
- Went through the 12 items, one check at a time, with the reason each one stops.
- Compared the versions on the sample data. The original code files 10 items and the code as it is now files 6. With the two rules of Part 2 and the earlier proposals, it would file 1.
- Checked that items held for old data are filed the next night if their account gets fresh data.
- Changed no code.

**My note: what I kept, changed or overrode, and why**

_Pending. I write this part myself._

## 15. Drop question 9, and the email I sent (2026-12-31)

**Context**

- 15:57, same conversation as prompt 14. Nothing open in the editor.
- The AI had listed the 9 open questions, asked me which ones I had sent, and asked whether to write the earlier proposals down as my decisions and start Part 2 with the rule for stale data.
- The part in English is pasted. It is the email I sent to The Hawkers Club, without the name of the person.

**Prompt**

> Na la 9 descartala, es muy minuciosa, no deberiamos cubrir eso.
>
> Hi [redacted],
>
> I'm working on the Dispute Queue case and have a few questions. I know it's last minute, so if you can't reply in time, don't worry: I'll go ahead with what I have, lean towards not filing, and explain it in the note.
>
> How many days exactly is "about a week" for out-of-date data? NG-02 was at 8 days on 3 December, so the number changes what gets filed.
> For items that have waited too long: how many days is the limit, what should that outcome be called, and which reason should be reported if the account is also off or its data is out of date?
> The fix won't undo what was already filed by mistake: F-2005 to F-2008 and the second dispute for F-2003. Would I have to do something about those, or is it enough to mention them in the note?
> Thanks!
>
> eso mande

**Translation**

> Nah, drop number 9, it goes into too much detail, we should not cover that. (The email.) That is what I sent.

**What the AI did**

- Took question 9 out of the open questions.
- Compared the email with the list. Questions 1, 2, 3, 4 and 8 were asked. Questions 5, 6 and 7 were not, so those stay as our own decisions.
- Added the questions to the draft of the operations note.
- I had not said whether to start Part 2. The AI took the email, where I say that I will go ahead with what I have, as a yes to the other proposals. It told me so before starting, and left the work uncommitted for me to review.

**My note: what I kept, changed or overrode, and why**

_Pending. I write this part myself._

## 16. The proposals are my decisions too (2026-12-31)

**Context**

- 16:00, sent while the AI was working on prompt 15.
- It answers the question that was still open: whether to write the earlier proposals down as my decisions and start with the rule for stale data.

**Prompt**

> Sí, anota con las propuestas, esas son decisiones mías también. Ahora ya entendí por qué queda un ítem de los 12.

**Translation**

> Yes, write it down with the proposals, those are my decisions too. Now I understand why one of the 12 items is left.

**What the AI did**

- Wrote the proposals down as decisions 3 to 10, each one linked to its question.
- Rule for stale data: wrote the tests first. 7 of the 9 new tests failed, because the item was filed. Then added the rule to `service.py`. All 34 tests pass, and 24 of them fail on the original code.
- Updated two of the 3 original tests. They called the service without scrape data, and the brief says to hold an item in that case.
- In the replay, F-2003, F-2004 and F-2012 are now held on both nights. That hides the duplicate of F-2003, so the replay no longer shows whether it is fixed. Checked that the tests for Report B still fail without that fix.
- Changed one of its own new tests. It would have failed with a longer limit, although it was not about that number.
- Tried wrong versions of the rule on separate copies of the code. Each one fails at least one test.
- Did not write the rule for long waits yet, and did not commit.

**My note: what I kept, changed or overrode, and why**

_Pending. I write this part myself._

## 17. Write the rule for long waits, and push everything (2026-12-31)

**Context**

- 16:06, same conversation as prompt 16. Nothing open in the editor.
- The rule for stale data was written but not committed. The AI had asked whether to commit it, push it without the notes, and go on with the rule for long waits.

**Prompt**

> Conseguir con las reglas de espera te referís a dejarlas en el código. Sí, seguí con eso y luego hacer push de las reglas y los tests y de todo lo que venimos trabajando.

**Translation**

> By going on with the rules for waiting you mean putting them in the code. Yes, go on with that, and then push the rules, the tests and everything we have been working on.

**What the AI did**

- Committed the rule for stale data on its own, `420d537`.
- Rule for long waits, `9920e21`: wrote the tests first. 5 of the 7 new tests failed, because the item was filed or showed another reason. Then added the rule between account off and stale data. All 41 tests pass, and 29 of them fail on the original code.
- In the replay only F-2001 is filed. It is the same result I had seen before I accepted the decisions.
- Tried wrong versions of the rule on separate copies of the code. Each one fails at least one test.
- Ran the 41 tests against each commit, to show which change makes which tests pass.
- Completed the draft of the operations note with both rules.
- Took "everything we have been working on" as the code, the tests and these notes. Left out my study notes, the setup of the AI tool, the brief and the zip.

**My note: what I kept, changed or overrode, and why**

_Pending. I write this part myself._
