# AI working log

I used Claude Code (model Claude Opus 5.6) in VS Code on 31 December 2026. The AI wrote the code changes, the tests and the text of these notes. I gave it the rules, chose between the options, corrected the notes and made the decisions that the brief leaves open.

This is a selection of my prompts, in order, with the reason for each one. I write to the AI in Spanish, and it translated them into English. I left out short prompts about the process, such as installing Python, commits, uploads or the format of this log, and some follow-up questions. A cut inside a prompt is marked with [...].

## 1. Understand the brief and set up the project

> This is a repository where we are going to do a challenge. So we have to make every effort for it to turn out well. You also have to understand every change, the brief, all the code and every decision. So I want you to set up the skills and the environment so that you remember this at all times. The brief is in the HTML file at the root. I want you to explain it to me in full detail.

**Why:** I wanted the AI to know the real rules before it touched anything, so I gave it the whole brief and asked it to keep it in mind the whole time. I also wanted to understand every detail myself. It reproduced both reports on the untouched code, and found one more item that nobody had reported: F-2008.

## 2. What each file does

> I want you to explain what each file in dispute-queue contains

**Why:** I wanted to know what each file does before changing any of them.

## 3. RETRY_LATER and the tests we were given

> Explain the retry later thing to me: where it is, how it works, and how it gets fixed. And explain the tests that are there now.

**Why:** The duplicate dispute starts there. I wanted to understand the cause, and what the tests covered, before choosing a fix.

## 4. Do not invent anything

> Well, as you can already see in the brief, you must not invent anything. If something is not clear, it is better not to file the claim than to file it. In other words, false negatives are better than false positives. You must also help me with the tests. You must keep a record of how they were at the beginning and what changes we made.

**Why:** The AI had filled in details that the brief leaves open: limits in days, an outcome name and an order for the reasons. The brief says those are not ours to invent, so I had them removed. I also asked for a record of the tests, to show how they were at the start and what we changed.

## 5. Save every prompt

> Also, the notes we are going to upload are those notes you talk about, the ones you say are your notes. Also, remember that we have to write down every prompt I give you, so make a skill to save that. And it should save the context of the prompt too.

**Why:** The brief asks for the prompts I used, in order. I asked for a tool that saves each one with its context.

## 6. Explain the brief again

> I want you to explain the brief to me so that it sticks in my mind

**Why:** I wanted the brief to stick in my mind, because I have to explain this work myself.

## 7. Is it too heavy to ask the portal about every item?

> Yes, make the two local commits and push.
>
> Asking, for every item, whether it is already in the portal each time a timeout happens. Wouldn't that be a heavy measure when we have a huge number of items loaded? Or do you think it is the most efficient answer? This is only a diagnostic question. I want you to give me your analysis. I don't want you to add code yet.

**Why:** The AI recommended asking the portal before every filing. I doubted it, because it could be too heavy with a lot of items, so I asked for an analysis before any code. Asking only after a timeout needs fewer lookups, but it can still file twice an item that an earlier run lost track of. That is why I kept the first option.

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

**Why:** I approved the fix for Report A and chose the one for Report B: ask the portal right before filing and, if it already has the item, keep that number and do not file another one. The code I pasted comes from the AI's earlier explanation. The part I cut is about the format of the operations note and of this log.

## 9. Show me the changes, and draw both options

> Show me the changes made in the code.
> Also make a diagram of the option we discarded, asking after a timeout. How would a case flow? And how it works now with the piece we added, also as a diagram. Do it with Mermaid, Obsidian, whatever.
>
> I did not quite understand the part about an item showing as FILED with a number from the night before. What would that number be?

**Why:** I wanted to see what had changed in the code, and to compare the option we discarded with the one we kept. I also had not understood how an item can show as filed with a number from an earlier night.

## 10. The questions are sent

> I already sent the email with the questions, but I wrote that we were short of time, that I was sending the questions, but that if they did not answer I would go on with the information we already have, the decisions I made and the proposed decisions from the old MD, which you can remind me of. And, of course, taking care of false positives and preferring false negatives. By that I mean that it is better not to file something, even if it should be filed, when we are not sure.

**Why:** I had already asked The Hawkers Club about the open details. If there was no answer in time, I needed decisions of our own that lean toward not filing, as the brief says. So I asked the AI to remind me of the proposals I had made it remove earlier.

## 11. Why would only one of the 12 items be filed?

> What would question 9 be? I mean, which questions are you talking about? And also, explain to me what happens with the 12 items. I mean, why would only one end up as filed?

**Why:** The AI talked about a question 9 without saying which list it came from. And with its proposals only one of the 12 sample items would be filed. I wanted to understand why before accepting them.

## 12. Drop one question, and the email I sent

> Nah, drop number 9, it goes into too much detail, we should not cover that.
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

**Why:** The AI had a question about how many items are filed per night and the limits of the real portal. I dropped it because it was too detailed and not something we should cover. The text in the middle is the email I had sent, without the name of the person.

## 13. The proposals are my decisions

> Yes, write it down with the proposals, those are my decisions too. Now I understand why one of the 12 items is left.

**Why:** Once I understood why only one item was left, I took the proposals as my own decisions: 7 days for the data, 30 days of waiting, the name `HELD_TOO_OLD` and the order of the reasons.

## 14. Write the rule for long waits

> By going on with the rules for waiting you mean putting them in the code. Yes, go on with that, and then push the rules, the tests and everything we have been working on.

**Why:** The decisions were made and the rule for old data was done. This was the last rule left to write, so I asked for it in the code, and then for everything to be pushed.

## 15. Review everything

> Let's go over the code, the tests and the operations note, to know what state they are in.

**Why:** Before sending the work, I wanted to know what state the code, the tests and the operations note were in.

## 16. Correct the operations note

> I confirm both limits. I confirm that account 9 does not exist in the JSON, and it is good that we detected it. And I don't know what you mean by having them check the real portal. And make it clear that the questions were sent. But decisions were made because of the little time left.

**Why:** I read the operations note and answered what it left to confirm: both limits stay, and NG-09 is not in the accounts file. I did not understand the line about the real portal, so it was written again in plainer words. I also wanted the note to say that we sent the questions, and that we decided without the answers because there was little time left.

## 17. What is the retailer's portal in a technical case?

> I don't understand what you mean by testing it in the retailer's portal. What would the retailer's portal be if this is a technical challenge?

**Why:** The operations note asks to look for F-2008 in the retailer's portal, and I did not see what that portal could be in a technical case. It belongs to the story in the brief: the code only has a stand-in for it. The line is in the note because the brief asks what we would check before going live.
