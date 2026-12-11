# HOW-TO - Turn your client outreach into a long game that compounds

Applying *The Long Game* to your AI-Automation agency outreach and lead-gen.

> Heads up: this lesson is audio-only (no transcript). This guide is built on the long-game / Fabian-strategy idea that the title and the war series around it point to. Listen to `audio.mp3` for Pope's own examples.

## 1. What problem this solves
**Are you facing this?** You send 50 cold emails to local businesses (dentists, gyms, estate agents) offering an AI chatbot or booking automation. Three reply. One says "not right now". You follow up once, get nothing, and **delete the lead from your head forever**. Next month you scrape 50 new businesses and do it all again. After three months you've "contacted" 150 businesses and own nothing: no relationships, no reputation, and a sending domain that's starting to look like spam.

That's the short game: every lead is a one-shot battle. The long game treats your lead list as a **tree you keep watering**. "Not right now" means "ask again in 6 weeks with something useful". Every month your list gets warmer instead of being thrown away.

- **This IS the fix** when your outreach gets some replies but almost no closes, you keep restarting from zero, or you feel the urge to get pushier or spammier to hit a number.
- **This is NOT the fix** when nobody replies at all. That's a broken offer or a broken message. Long-game nurturing of a bad offer just repeats the bad offer more politely. Fix the offer first. It's also not the fix if you need money this week to survive. Then you need a short-term cash plan running next to this, not instead of it.

## 2. Before you start
- **A lead tracker:** a free Google Sheet (https://sheets.google.com). The ready-made columns are in `build/README.md`.
- **Your email:** a Gmail or Google Workspace account (https://mail.google.com). Send from a **separate outreach domain** if you have one, so your main domain's reputation is protected.
- **Optional automation:** your self-hosted n8n at flow.titanstudy.com (docs: https://docs.n8n.io). The importable workflow is `build/n8n/workflow.json`. It only needs Google Sheets + Gmail credentials (OAuth logins) set up in n8n.
- **Templates:** `build/long-game-nurture-sequence.md` and `build/weekly-long-game-scorecard.md`.
- **Cost:** no money and no paid API key. The only server is the n8n one you already run, and the whole method also works by hand with just the Sheet.

## 3. Step-by-step
1. **Pick your one niche** (for example, dental clinics in your region). The long game only compounds if the same people keep seeing you. Hopping niches resets the clock.
2. **Build the tracker.** Make a Google Sheet with the columns in `build/README.md`. The most important ones are `stage`, `last_touch`, `next_touch` and `touch_count`.
3. **Change your "no reply" rule.** Old rule: two emails, then gone. New rule: **no lead is ever deleted**. It just moves to the `nurture` stage with a `next_touch` date 3 to 6 weeks out. Only remove someone if they say "stop" (and always honour that straight away).
4. **Write value touches, not "just checking in".** Use the 6-touch sequence in `build/long-game-nurture-sequence.md`. Every touch gives them something: a tip, a mini case study, a free 2-minute Loom audit of their booking page. The pitch shows up only every third touch.
5. **Set a survival limit.** Cap new cold emails at a safe daily number (for example 20 to 30 per inbox) so your domain never gets flagged as spam. Getting your domain banned is a **wipe-out**, and the long game is about never getting wiped out.
6. **Water it weekly.** Every Monday, open the sheet, filter `next_touch <= today` and send those. The n8n workflow can draft them for you each morning. It creates **drafts, not sends**, so you stay in control.
7. **Score yourself every Friday** with `build/weekly-long-game-scorecard.md`. Did the list get warmer this week (more replies, more "maybe later"s, more people who know your name)?
8. **Commit to 90 days before judging it.** Write the date 90 days from today at the top of the sheet. That stops you quitting in the boring middle.

## 4. Testing
Ask yourself: **"If I stopped all new outreach today, would leads still come to me in 3 months?"** If yes, because people know you, remember a useful tip you sent or got referred, you're playing the long game. If no, you're still just buying apples.

Hard checks after 4 weeks:
- Your tracker has **zero leads with an empty `next_touch`** (unless they asked you to stop).
- At least **one reply came from a 3rd-or-later touch**. That's proof the nurture is doing work a one-shot email can't.
- Your spam complaints and bounce rate stayed low (under about 2% bounces). You survived.
- In n8n, the workflow's execution log shows it ran each morning and the Gmail Drafts folder has the right people in it.

## 5. How this exact example was applied
**Before (short game):** a Google Sheet of 120 dental clinics. Each got an Instantly-style cold email ("We build AI receptionists, want a demo?") plus one follow-up. 4 replies, 1 call, 0 clients. The other 116 were marked `dead` and forgotten. Next month: new scrape, same script.

**After (long game):**
- The `dead` column became `stage = nurture` with `next_touch` spread over the next 6 weeks, so it's not 116 emails in one day.
- **n8n workflow at flow.titanstudy.com** (`build/n8n/workflow.json`):
  - **Schedule Trigger** runs every weekday at 8:00.
  - **Google Sheets** node (*Get Rows*) reads the `Leads` tab.
  - **Code** node keeps only rows where `stage` isn't `client` or `stop` and `next_touch` is today or earlier. It works out which touch (1 to 6) is next and picks the matching subject and body.
  - **Gmail** node (*Create Draft*) writes a personalised draft for each due lead.
  - **Google Sheets** node (*Update Row*, matched on `email`) sets `last_touch` to today, bumps `touch_count` and sets `next_touch` 21 days later.
- Touch 2 changed from "just following up" to: *"Hi Dr Patel, quick one: I checked how your site handles bookings after 6pm. It sends people to a phone line that's closed. Clinics we've looked at lose roughly 1 in 5 evening enquiries this way. Here's a 90-second video showing what I found: [Loom]. No pitch, just thought you'd want to know."*
- The Friday scorecard tracks one long-game number: **warm leads** (anyone who's replied at least once, ever). It grew week by week instead of resetting to zero each month.

The result to expect: fewer new emails sent, more replies per email, and a list that's worth more every month. That's the "tree" Pope's long game is about.

## 6. How YOU would apply it
- Where am I treating a "no" or "no reply" as the end, when it's really "not yet"?
- What's my **wipe-out risk** in outreach (spam flags, a burned reputation in a small niche, burning out at 200 emails a day), and what's my cap?
- Does every message I send **give value**, so that the 6th email is welcome and not annoying?
- Am I judging a method after 2 weeks when it needs 90 days?
- Who does time favour? Is my list getting warmer each week, or am I just spending energy?

**When this is the wrong tool:** when the offer itself is broken (zero replies from a fair test of 100+ emails), patience just delays the fix, so change the offer first. It's wrong when you need cash within days, so run a quick-cash plan next to it. It's wrong for leads who've said "stop", who must be removed for good (that's also the law in many places, like the UK/EU GDPR and US CAN-SPAM rules). And it's wrong for one-off markets where the same buyer never comes back. Don't use "long game" as an excuse for avoiding the scary short-term work of actually asking for the sale.

## 7. When you want to... keep getting clients instead of starting from zero every month
1. Choose one type of business to help, and stick with it.
2. Put every business you contact in a spreadsheet, and never delete anyone unless they ask you to stop.
3. When someone doesn't reply, write a date 3 to 6 weeks away to message them again.
4. When you message them again, send something helpful (a tip, a quick video, a small example), not "just checking in".
5. Every Monday, message everyone whose date has arrived. A free n8n robot can prepare the emails for you.
6. Don't send so many emails that you look like spam. Staying in the game matters more than going fast.
7. Every Friday, count how many people have ever replied to you. Watch that number grow.
8. Give it 90 days before you decide whether it works.
