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
