# HOW-TO - Find and fix the one bottleneck in your outreach

Applying "More Volume is Not Always the Solution" to your AI-Automation agency client outreach (the cold emails / DMs you send to land automation clients, partly run through n8n at flow.titanstudy.com).

## 1. What problem this solves
**Are you facing this?** You've been sending cold emails or DMs to local businesses offering AI automations. You send loads. Replies are rare, calls are rarer, and nobody has paid yet. Your instinct says "double it - it's a numbers game", so you raise the daily limit in your n8n send workflow, add another lead list, maybe buy another tool.

This lesson is the fix when **you already have a decent amount of volume and the results are near zero at some step**. It tells you to stop adding and start diagnosing: find the exact step where things die, and fix only that.

It is **not** the fix when you genuinely have almost no volume (e.g. you've sent 12 messages total). Then you don't have enough data to find a bottleneck - in that case, the honest answer really is "do more reps first", until each step has roughly 30-100 attempts behind it.

## 2. Before you start
- **A spreadsheet** to count your funnel (funnel = the chain of steps from first message to paying client): Google Sheets, free - https://sheets.google.com
- **The Bottleneck Finder tool** in this lesson: `build/index.html`. Open it in any browser. No money, no API key, no server, no internet needed. Your numbers are saved only in your own browser.
- **The checklist**: `build/bottleneck-checklist.md` - the list of specific things to check at each step once you've found which step is broken.
- Optional: your n8n instance (https://flow.titanstudy.com) if you want the counts to be logged automatically. Not required - counting by hand for the last 2-4 weeks is fine.

Cost: **£0. No API key. No server.**

## 3. Step-by-step
This is an IDEA lesson, so the steps are thinking passes.

1. **Pick a time window.** The last 2 to 4 weeks of outreach. Long enough to have real numbers.
2. **Write your chain as steps.** For the agency, use:
   Messages sent -> Replies (any) -> Positive replies (interested) -> Calls booked -> Calls that happened -> Proposals sent -> Clients signed -> Clients happy / paying again.
3. **Count every step.** Search your inbox, your sent folder, your calendar, your n8n executions list. Write one number per step. No guessing.
4. **Work out each step's conversion** (the % that made it from the step before to this one). Example: 4 replies from 300 sent = 1.3%.
5. **Find the FIRST step that is clearly weak AND has enough data.** Use the Bottleneck Finder: paste your numbers in and it highlights it. Rough starting targets for cold outreach: replies 3%+ of sent (5%+ is good), positive 30%+ of replies, booked 40%+ of positive, show-up 70%+ of booked, closed 20%+ of calls held. These are rough rules of thumb, not laws - adjust them once you have your own history.
6. **Ignore everything after that step.** If replies are broken, your sales call script doesn't matter yet - nobody's reaching the call.
7. **Ask the lesson's question out loud:** "What is actually stopping me from getting the NEXT result?" Then go through that step's section in `build/bottleneck-checklist.md` and write 2-3 specific suspects (e.g. "emails go to spam", "first line is about me, not them", "I'm messaging businesses that don't have this problem").
8. **Change ONE thing.** Not five. If you change five things you won't know which one worked.
9. **Run the same volume again** (don't raise it) for a fair test - e.g. another 200 messages.
10. **Re-count and compare.** If the step improved past the target, the bottleneck has moved down the chain - go back to step 5 with the new numbers. If not, try the next suspect on your list.
11. **Only when every step hits its target** do you increase volume. Now "more" multiplies a working machine instead of a broken one.

## 4. Testing
Ask yourself these and answer honestly:
- "Can I name the ONE step that is my bottleneck right now, with a number to prove it?" If you can't name it with a number, you haven't done step 3 properly.
- "Is the change I'm making aimed at THAT step, or at something I just enjoy working on?"
- "After my fix, did that step's % actually go up on a similar amount of volume?"
- "Did I avoid raising volume until the broken step was fixed?"

Good result looks like: your notes say something like *"Bottleneck: reply rate 0.7% on 420 sends. Suspect: spam folder. Fix: warmed-up domain + plain text. New reply rate: 3.9% on 400 sends. Next bottleneck: booked calls."* That's the lesson working.

## 5. How this exact example was applied
Illustrative worked case on the agency outreach (numbers are an example of the pattern, swap in your own):

**Before.** An n8n workflow on flow.titanstudy.com runs every weekday:
`Schedule Trigger (9:00)` -> `Google Sheets: Get Rows` (lead list of dentists / gyms / estate agents) -> `Limit` (100 rows) -> `OpenAI: Message a Model` (writes a "personalised" email) -> `Gmail: Send` -> `Google Sheets: Update Row` (status = sent).

After 3 weeks: **1,500 sent, 6 replies (0.4%), 1 positive, 0 calls.** The plan was to change the `Limit` node from 100 to 200 and add a second Gmail account.

The prompt in the OpenAI node was:
> "Write a cold email to {{business_name}} offering our AI automation services. Mention that we build chatbots, automations and AI agents that save time and money. Include a call to action to book a 30 minute call. Be professional."

**Finding the bottleneck.** Numbers into the Bottleneck Finder: the first collapsed step is **Replies** - 0.4% on 1,500 sends is way below ~3-5%, and 1,500 is more than enough data. So calls, proposals, pricing, delivery - all ignored for now. Checklist suspects for "no replies":
1. Deliverability (do emails even reach the inbox?) - sent 5 test emails to friends' Gmail/Outlook: 3 landed in spam. Brand-new domain, no warm-up, 100/day from day one.
2. The message - the generated emails all opened with "I hope this email finds you well. We are an AI automation agency..." Generic, about us, asks for 30 minutes from a stranger.
3. The list - fine for now (businesses with phones ringing all day do have the problem).

**After (one change per test round).**
- Round 1 - deliverability: dropped sending to 30/day per inbox while the domain warmed up, removed links and images, plain text. Same total over the test window. Tests now land in inbox.
- Round 2 - message: new prompt in the OpenAI node:
> "Write a cold email under 70 words to the owner of {{business_name}}, a {{niche}} in {{city}}. First line: one specific observation about their business from this info: {{website_notes}}. Second line: one problem businesses like theirs usually have (e.g. missed calls after hours, slow replies to enquiries). Third line: one result we could get them, stated plainly, no hype words like 'revolutionise' or 'cutting-edge'. End with a low-effort question they can answer in one word, e.g. 'Worth me sending a 2-minute video showing how?' No greeting fluff, no 'I hope this finds you well'. Plain text."

Result after the next 600 sends: **22 replies (3.7%), 9 positive.** Reply step now passes (target 3%). The weak spot moves down to **Calls booked** (2 of 9 positive). The Bottleneck Finder honestly says "not enough data" there yet (only 9 positive replies, under the 30-attempt minimum), so the plan is: keep the same steady volume to gather more positive replies, and meanwhile tighten the obvious leak - answering interested replies within an hour with a calendar link instead of a day later. Volume still not raised beyond what the warmed-up inboxes can safely send.

## 6. How YOU would apply it
- "If I'm honest, what am I planning to do MORE of this week - and do I know that thing actually works yet?"
- "Where in my chain do the numbers drop off a cliff, and how many attempts are behind that number?"
- "Am I spending time on a step that's AFTER my bottleneck (polishing my proposal when nobody books calls)?"
- "What is the single change I'll test, and what number will tell me it worked?"
- "The same goes for TitanStudy: is my problem really 'not enough visitors', or do visitors arrive and leave before trying a quiz?"

**When this is the wrong tool:** when you don't have enough volume to see a pattern yet (a few dozen attempts total) - then the real bottleneck *is* volume, and the answer is simply do more reps. Also wrong when every step already converts well and you're just small: then more volume is exactly right. And don't use "finding the bottleneck" as a new excuse to analyse forever instead of sending messages - the diagnosis should take an hour, not a week.

## 7. When you want to... stop working harder and start working on the right thing
Step 1. Write down every step between "I contact someone" and "they pay me".
Step 2. Count how many people reached each step in the last few weeks.
Step 3. Look for the step where almost everyone disappears. That's your jam.
Step 4. Don't touch anything else. Only think about that one step.
Step 5. Ask: "Why are people getting stuck right here?" Write 2-3 guesses.
Step 6. Fix the most likely guess. Just one.
Step 7. Do the same amount of work again and count again.
Step 8. If that step got better, find the next jam. If not, try your next guess.
Step 9. Only do MORE (more messages, more hours) once nothing is jammed.
