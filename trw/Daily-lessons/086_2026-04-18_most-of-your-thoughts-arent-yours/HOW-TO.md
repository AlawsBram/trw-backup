# HOW-TO - Filter your outreach beliefs and test the ones you borrowed

Applying *Most of Your Thoughts Aren't Yours* to **your AI-Automation agency client outreach** (cold emails / DMs selling AI systems, built on your n8n at flow.titanstudy.com).

## 1. What problem this solves
**Are you facing this?** You planned to send 30 cold emails today. Then you scrolled X over breakfast, saw a thread saying "cold email is dead in 2026, everyone uses AI spam filters now", and you sent zero. Last week you dropped the dentist niche because a YouTube comment said "dentists are saturated". Your outreach volume goes up and down with whatever your feed said that day, and you can't explain your own numbers because you've never really collected them.

This lesson **is the fix** when your decisions are being changed by other people's opinions that you've never tested. It **is not the fix** when you already have your own data and it clearly says something isn't working (e.g. you sent 300 emails to a niche with 0 replies) - then the problem is your offer, list or copy, not borrowed thinking. It's also not a licence to ignore all advice: you still learn from others, you just test before you obey.

## 2. Before you start
- **Pen and paper**, or a free notes app - nothing else is strictly needed.
- Optional: the belief tracker in this folder, `build/index.html` - open it in any browser, it saves to your own browser only (no account, no server).
- Optional: the printable checklist `build/belief-filter.md`.
- Optional: a free Google Sheet (https://sheets.google.com) to log your outreach numbers.
- For the test itself: whatever you already send outreach with (Gmail, or your n8n at flow.titanstudy.com).

**Costs: no money, no API key, no server.**

## 3. Step-by-step
1. **Brain dump (5 min).** Write every belief you hold about outreach and your agency right now. Start each with "I believe...". Examples: "I believe cold email is dead", "I believe dentists are saturated", "I believe nobody replies without a free audit".
2. **Source pass.** Next to each belief, write where it came from. Be honest: "a tweet", "an Instagram reel", "a guy in the chats", "my own 120 emails last month". If you can't remember, write "unknown" - that counts as borrowed.
3. **Tag each one** as **MINE** (built from my own actions/results with numbers) or **BORROWED** (someone else's opinion, or no numbers).
4. **Run the 3-question filter** on every BORROWED belief:
   - Does acting on this **help me move forward** or give me an excuse to stop?
   - Is it based on **real data** or **opinion**? (Did the person show numbers?)
   - Does it match **what I've seen with my own eyes**?
5. **Pick the ONE borrowed belief that is costing you the most** - usually the one that makes you do *less* outreach.
6. **Design a tiny test** that would prove it right or wrong: a fixed number (e.g. 50 emails), one niche, one offer, 7 days. Write down *before* you start what result would make you believe it ("under 1 reply in 50 = maybe true").
7. **Run the test and log numbers** - sent, opened (if you track), replied, calls booked.
8. **Give a verdict**: Confirmed / Busted / Still unknown (need more data). Move it into your "MINE" list with the numbers attached.
9. **Daily habit (30 sec):** when a strong opinion hits you after scrolling, pause and ask, "Is this thought even mine?" Add it to the list instead of acting on it.

## 4. Testing
Ask yourself these after a week:
- **Can I point to a number for every belief that changes my outreach?** If yes, you did it right.
- **Did I change my plan this week because of something I scrolled past, with no new data of my own?** If yes, go back to step 2.
- **Is my daily outreach volume steady,** or did it swing with my mood/feed?
- Good sign: your belief list has a "MINE" column that is *growing*, each with a date and numbers.

## 5. How this exact example was applied
**Before (borrowed thinking):**
| Belief | Source | Effect on action |
|---|---|---|
| "Cold email is dead" | X thread, no numbers | Sent 0 emails for 4 days |
| "Dentists are saturated with AI agencies" | YouTube comment | Dropped the niche |
| "You need a fancy website before outreach" | A reel | Spent 2 days on a landing page instead of selling |

**Filter pass on "Dentists are saturated":** Moves me forward? No - it's a reason to stop. Data or opinion? Opinion, no numbers. Seen with my own eyes? I've emailed 0 dentists. -> **BORROWED, test it.**

**The test:** 50 dental clinics from Google Maps in one region. Offer: "an AI assistant that answers missed calls and books appointments" - built as a demo in n8n at flow.titanstudy.com (Webhook node -> AI Agent node with an OpenAI/Claude chat model -> Google Calendar node to book -> Gmail node to confirm). Sent with a simple n8n flow: Google Sheets node (lead list) -> Wait node (spacing sends) -> Gmail node -> Google Sheets node (log "sent" + date). Pass line written before starting: "2+ replies from 50 = niche is alive for me."

**After (own data, example numbers):**
| Belief | Source | Verdict |
|---|---|---|
| "Dentists are saturated" | My 50 emails, 7 days: 3 replies, 1 call booked | **BUSTED** for me - keep going |
| "Cold email is dead" | Same test: 6% reply rate | **BUSTED** - fix copy, don't stop |
| "Need a fancy site first" | Call booked with no site | **BUSTED** |

(Those numbers are an example of what to log - your real numbers are what count.)

## 6. How YOU would apply it
- **Which belief made me do *less* work this week, and where exactly did I get it?**
- **What number would prove it wrong, and how cheaply can I get that number in 7 days?**
- **Which 3 accounts I follow put the most untested "truths" in my head - should I mute them?**
- **Is my trading bot / TitanStudy / outreach decision based on my own logs, or on a screenshot someone posted?**
- **Am I using "it's saturated" as a real conclusion, or as a comfortable excuse?**

**When this is the wrong tool: when you already have solid numbers of your own, re-questioning them forever is just procrastination with extra steps - act on your data. It's also the wrong tool for things you genuinely can't test cheaply or safely (legal rules, tax, platform terms of service, risking real money on a trading claim) - there, trust a proper expert or the official source instead of "testing it yourself".**

## 7. When you want to... stop letting random posts decide what you do
1. **Step 1:** Write down what you believe about your work, one line each.
2. **Step 2:** Next to each, write who told you that.
3. **Step 3:** If it came from your own results with numbers, keep it. If it came from someone else, put a question mark on it.
4. **Step 4:** Pick the question-mark belief that's stopping you the most.
5. **Step 5:** Do a small, cheap test for a week (like sending 50 messages) and count what happens.
6. **Step 6:** Decide based on your own count, not the post.
7. **Step 7:** Every time a strong opinion pops into your head after scrolling, pause and ask: "Is this thought even mine?"
