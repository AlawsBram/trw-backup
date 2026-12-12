# HOW-TO - Unstick your stalled decisions with the two-way door test
Applying **Cost of Inertia** to **TitanStudy** (titanstudy.com, its quiz pages and AI tutor prompts).

## 1. What problem this solves
**Are you facing this?** You've had a "TitanStudy improvements" list for weeks, but nothing on it is live. You keep switching between three email tools for sending quiz reminders. You've rewritten the homepage headline in a Google Doc eight times and never published one. You're comparing AI models for the tutor in a spreadsheet instead of letting real students use one. It feels like careful work. In reality, no student has seen any of it, so you've learned nothing new.

**This is the fix when** you're stuck on a choice you could undo later in a few hours: a tool, a page layout, some wording, a prompt, a plugin, a quiz format.

**This is NOT the fix when** the choice really is hard to undo: taking money from parents for a year of tutoring, promising how student data will be used, signing a long contract, or giving a business partner a share of TitanStudy. Those deserve slow, careful thinking. This method helps you *tell the two apart*, so you only go slow where it matters.

## 2. Before you start
- **Nothing to pay for. No API key. No server.**
- A place to write a list: a notes app, paper, or a free Google Sheet (https://sheets.google.com).
- The checklist in this folder: `build/door-check-checklist.md`.
- Optional: the small tool in this folder, `build/index.html` - double-click it to open it in any web browser. It runs offline on your computer and sends no data anywhere.
- A timer (your phone is fine) for the 5-minute rule.

## 3. Step-by-step
1. **Dump every open decision.** Spend 10 minutes writing down every TitanStudy choice you haven't made yet. Include the ones you're "still researching". Write each one as a question: "Which email tool sends quiz reminders?"
2. **Write how long each one has been open.** Days or weeks. Be honest - this number is your cost of inertia.
3. **Ask the door question for each one: "If this turns out wrong, what does undoing it cost?"** Write a rough answer in hours or money. "Swap email tool: ~3 hours to move the contact list." "Sign 12-month prepaid plans: refunds, angry parents, broken trust."
4. **Label it.** Can be undone in a day or less, with no lasting harm to other people, money or legal position -> **two-way door**. Otherwise -> **one-way door**. If you're unsure, check the red-flag list in the checklist: money you can't get back, legal contracts, personal data of students (many of them minors), long lock-ins, giving away ownership.
5. **Do the broken-math check on each two-way door.** Compare *days already spent deciding* with *hours it would take to switch later*. If you've spent 3 weeks to avoid a 2-hour fix, the math is broken - you stop researching now.
6. **Two-way doors: set a 5-minute timer and pick.** Use one simple rule: free tier, already familiar, or most popular. When the timer ends, write down your pick and *the date you'll review it* (for example, in 2 weeks).
7. **Ship it the same day.** Publish the headline, connect the tool, deploy the prompt. "Good enough to start" is the bar.
8. **Write down what "it's not working" would look like** before you look at results. Example: "If fewer than 20% of reminder emails get opened, I switch tools."
9. **One-way doors: give them a proper slot.** Put each one on the calendar with a deadline, list the questions you need answered, and talk to the right person (a parent, an accountant, a lawyer, a mentor). Slow is correct here, but it still needs a deadline.
10. **On review day, keep it or walk back out.** Use the live numbers, not your feelings. Changing your mind on a two-way door is not failure. It's the whole point.

## 4. Testing
Ask yourself these questions after one session:
- "Is every item on my list labelled two-way or one-way, with a reason?"
- "Did every two-way door get a pick **today**, and is at least one of them **live**, where a real student can see it?"
- "Does every live change have a review date and a written 'not working' line?"
- "Is anything still open just because I'm scared, not because it's really a one-way door?"

**You did it right if:** the number of open decisions dropped sharply, at least one change is live within 24 hours, and the only items still open are true one-way doors with a deadline. **You did it wrong if** you made a new comparison spreadsheet about which decisions to make.

## 5. How this exact example was applied
**Project:** TitanStudy (titanstudy.com).

**Before - the stuck list (open for 3+ weeks):**
| Decision | Time stuck | Honest undo cost |
|---|---|---|
| Email tool for quiz reminders: Brevo vs MailerLite vs n8n + Gmail | 3 weeks | ~3 hours (export the contact CSV, re-point the n8n workflow at flow.titanstudy.com) |
| Homepage headline | 2 weeks, 8 drafts | 2 minutes (edit the text) |
| Model behind the AI tutor | 3 weeks of spreadsheet comparisons | ~10 minutes (change the model name in the API call / n8n node) |
| Quiz page: one question per screen vs all on one page | 10 days | ~2 hours of front-end changes |
| Offer a 12-month prepaid "Exam Year" plan to parents | 1 week | **High**: refunds, promises to families, payment terms |
| Store students' full names + school in the tutor chat logs | not yet thought about | **High**: you can't take back a leak of children's data |

**Door labels:** the first four are **two-way doors**. The last two are **one-way doors**.

**After - what was done:**
- **Email tool:** 5-minute timer. Picked the n8n route the site already uses: a **Schedule Trigger** node -> **Google Sheets** node (read the students due for a quiz) -> **Gmail** node (send the reminder). No new account needed. Review date set for 2 weeks; the "not working" line is open rate under 20%.
- **Headline:** before - *"TitanStudy - Online Tutoring and Quizzes for Students."* After (shipped the same hour) - *"Find your weak topics in 10 minutes - then fix them with a 24/7 AI tutor."* Review: compare free-quiz signups for the week before and after.
- **AI tutor model:** stopped comparing. Kept the current model and made one prompt change, then shipped it. Before, the tutor system prompt was: *"You are a helpful tutor. Answer the student's question."* After: *"You are TitanStudy's tutor. Never give the final answer first. Ask the student what they've tried, give one hint at a time, and after they solve it, give one similar practice question."* If the replies get worse, rolling back takes one paste.
- **Quiz layout:** shipped one-question-per-screen on a single quiz page only (a 2-hour change). The live completion rate will decide it.
- **12-month prepaid plan (one-way):** *not* rushed. Booked a calendar slot for 2 weeks away to settle the refund policy and the wording of the payment terms. Until then, monthly plans only, which is itself a two-way door.
- **Student data in chat logs (one-way):** slowed right down. Decision: don't store full names or school names in tutor logs. Use a student ID only. This is a careful, permanent-minded choice, which is exactly what one-way doors deserve.

**Result:** 4 decisions that had been stuck for weeks were closed in about 30 minutes, 3 changes went live the same day, and the two risky items got proper time *with a deadline* instead of quietly hanging around.

## 6. How YOU would apply it
- "Which decision have I 'researched' the longest, and what would undoing it really cost in hours?"
- "Am I calling this a one-way door because it really is permanent, or because choosing feels scary?"
- "What's the smallest version of this I could make live today, so real students give me data?"
- "Does this choice touch money I can't get back, a contract, other people's private data, or ownership of my business? If not, why is it still open?"
- "What number, checked on what date, would tell me to walk back through the door?"

**When this is the wrong tool:** Don't use "decide in 5 minutes" on real one-way doors: signing contracts or leases, selling part of your business, taking a year's payment up front, collecting or sharing personal data (especially children's), or putting real money into a trading bot that can't be stopped quickly. Also don't use it as an excuse to ship something that could actually hurt someone, like a tutor prompt that might give students wrong exam answers with no checking. And if switching later would mean moving thousands of users' data, it has probably become a one-way door, so slow down.

## 7. When you want to... stop getting stuck on choices and actually get things done
1. Step 1: Write down every choice you keep putting off.
2. Step 2: For each one, ask: "If I pick wrong, can I easily change it back?"
3. Step 3: If **yes**, give yourself 5 minutes, pick the simplest option, and put it out into the world today.
4. Step 4: Write down a date to check how it's going and what "bad" would look like.
5. Step 5: If **no** (it costs lots of money, involves a contract, involves other people's private info, or can't be undone), slow down, ask someone who knows, and give yourself a deadline to decide.
6. Step 6: On the check date, look at what actually happened. Keep it if it works, change it if it doesn't.
7. Step 7: Remember that trying something and learning is better than planning forever and learning nothing.
