# AI working log

I used Claude Code (model Claude Opus 5.6) in VS Code on 31 December 2026. The AI wrote the code changes, the tests and the text of these notes. I gave it the rules, chose between the options, corrected the notes and made the decisions that the brief leaves open.

This is a selection of my prompts, in order, with the reason for each one. I write to the AI in Spanish. The AI translated the prompts into English and tidied up the wording, without changing what they ask for. I left out short prompts about the process, such as installing Python, commits, uploads or the format of this log, and some follow-up questions. A cut inside a prompt is marked with [...].

## 1. Understand the brief and set up the project

> This repository is for a technical challenge, and it needs maximum effort. You have to understand the brief, all the code, every change and every decision. Set up the skills and the environment so that you keep this in mind at all times. The brief is in the HTML file at the root. Explain it to me in full detail.

**Why:** I gave the AI the whole brief before it touched any code, so that it worked with the real rules, and I asked it to keep them in mind the whole time. I also asked for a full explanation, because I have to understand every detail myself. It reproduced both reports on the untouched code and found one more item that nobody had reported: F-2008.

## 2. What each file does

> Explain to me what each file in dispute-queue contains.

**Why:** I wanted to know what each file does before anything changed. The AI read them all, ran the tests and the replay on the untouched code, and showed me where both problems were.

## 3. RETRY_LATER and the existing tests

> Explain `RETRY_LATER` to me: where it is, how it works and how to fix it. Explain the existing tests too.

**Why:** The duplicate dispute starts there. I asked about the cause, and about what the tests covered, before choosing a fix. The AI compared two fixes on a separate copy of the code and recommended one, which I questioned in prompt 7.

## 4. Do not invent anything

> As the brief says, you must not invent anything. If something is not clear, it is better not to file the claim than to file it. In other words, false negatives are better than false positives. You must also help me with the tests, and keep a record of how they were at the start and what changed.

**Why:** The AI had filled in details that the brief leaves open: limits in days, an outcome name and an order for the reasons. The brief says that those are not mine to invent, so I had them removed. I also repeated the main rule: when in doubt, do not file. The record of the tests shows which ones fail on the original code.

## 5. Save every prompt

> The notes to be uploaded are the ones you have been calling your notes. Also, remember that every prompt I give you has to be written down, so make a skill that saves them, with the context of each one.

**Why:** The brief asks for the prompts I used, in order. A tool that saves each one with its context means that none is lost.

## 6. Know the brief well

> Explain the brief to me so that I remember it well.

**Why:** Nothing was fixed yet, and I had not sent my questions yet. I wanted to know the brief well first, because I have to explain and defend this work myself.

## 7. Is it too heavy to ask the portal about every item?

> Yes, make the two local commits and push.
>
> About asking the portal, for every item, whether it already has it each time there is a timeout: wouldn't that be heavy with a very large number of items? Or do you think it is the most efficient option? This is only a diagnostic question. Give me your analysis, and do not add any code yet.

**Why:** The AI had recommended asking the portal before every filing. Before accepting it, I asked for an analysis with no code, because it could be too heavy with a lot of items. The AI counted the calls: asking only after a timeout needs fewer lookups, but it can still file twice an item that an earlier run lost track of. The brief says that must never happen, so I kept the first option.

## 8. Fix both reports

> Yes. [...]
>
> `find_disputes` is called right before filing:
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
> The try/except stays the same. If the portal already has the dispute, that number is saved and no other one is filed.

**Why:** I approved the fix for Report A and chose the one for Report B: ask the portal right before filing and, if it already has the item, keep that number and do not file another one. I pasted the exact code, from the AI's earlier explanation, so there was no doubt about which option I meant. The part I cut is about the format of the operations note and of this log.

## 9. Review the changes, and compare both options

> Show me the changes made in the code.
>
> Also make a diagram of the discarded option, asking after a timeout: how would a case flow? And another one of how it works now, with the added piece. Use Mermaid, Obsidian or any other tool.
>
> I did not fully understand how an item can show as `FILED` with a number from the night before. What would that number be?

**Why:** I asked to see the code before approving the commits. I also compared the option I discarded with the one I kept, to see how the same case goes through each one. And I asked about the one thing I had not understood: how an item can show as filed with a number from an earlier night.

## 10. The questions are sent

> I have already sent the email with the questions. In it I said that time was short and that, if there was no answer, I would go on with the information available, the decisions I made and the ones proposed in the old decisions file. You can remind me of those. And of course, false positives have to be avoided and false negatives preferred: if there is any doubt, it is better not to file something, even if it should be filed.

**Why:** The open details belong to the people who run the service, so I had asked them first. Without an answer in time, the brief says to make the call that fails toward not filing. So I asked the AI for the proposals I had made it remove earlier, and repeated that rule before deciding anything.

## 11. Why would only one of the 12 items be filed?

> What is question 9? Which questions are you talking about? Also, explain to me what happens with the 12 items. Why would only one end up as `FILED`?

**Why:** With the AI's proposals, only one of the 12 sample items would be filed. Before accepting them, I wanted to know why each of the others was not. The AI had also mentioned a question 9 without saying which list it came from.

## 12. Drop one question, and the email I sent

> Drop question 9. It goes into too much detail, and it should not be covered.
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
> That is what I sent.

**Why:** The AI had added a question about how many items are filed per night and the limits of the real portal. I dropped it because it was too detailed for this case. The text in the middle is the email as I sent it, without the name of the person. It uses an example from the data, NG-02 at 8 days, to show why the number matters.

## 13. The proposals are my decisions

> Yes, write them down with the proposals. Those are my decisions too. Now I understand why only one of the 12 items is left.

**Why:** I took the proposals as my own decisions only after I understood what they do to the 12 items: 7 days for the data, 30 days of waiting, the name `HELD_TOO_OLD` and the order of the reasons. They are written down with the reason for each one, because the brief asks what I decided and why.

## 14. Write the rule for long waits

> By going on with the rules for waiting, you mean putting them in the code. Yes, go on with that. Then push the rules, the tests and everything done so far.

**Why:** I made sure of what the AI meant before saying yes. The decisions were already made, so the rule follows them. The AI wrote its tests first, and 5 of the 7 failed before the rule was added.

## 15. Review everything

> Review the code, the tests and the operations note, so that I know what state they are in.

**Why:** I wanted a full check before sending anything. The AI ran the tests again: all 41 pass on the final code, and 29 of them fail on the original. It also checked every figure in the operations note against the sample data.

## 16. Correct the operations note

> I confirm both limits. I also confirm that account 9 is not in the JSON file, and it is good that it was detected. I don't know what you mean by having them check the real portal. Also, make it clear that the questions were sent, but that decisions were made because of the little time left.

**Why:** I read the operations note and answered what it left to confirm: both limits stay, and NG-09 is not in the accounts file. I did not understand the line about the real portal, so I said so and it was written again in plainer words. I also wanted the note to be open about the questions: I sent them, and I decided without the answers because there was little time left.

## 17. What is the retailer's portal in a technical case?

> I don't understand what you mean by testing it in the retailer's portal. What would that portal be, if this is a technical challenge?

**Why:** I have to be able to defend every sentence in the note, and I could not explain this one. The portal belongs to the story in the brief: the code only has a stand-in for it. The line is in the note because the brief asks what I would check before going live.
