# HOW-TO - Set up your environment so daily outreach happens on autopilot

Applying **Help Yourself Bruv** to **your AI-Automation agency client outreach** (the daily messages you send to local businesses to sell them AI systems).

## 1. What problem this solves
**Are you facing this?** You *know* you should send outreach every morning. Then the morning comes. You open the laptop, Discord pings, you check one Polymarket position, then you remember you have no leads ready. Finding 20 businesses and writing something personal about each one takes 40 minutes, so you "just quickly" fix something in n8n instead. By lunch you've sent 3 messages, or none. You tell yourself you need more discipline.

**This is the fix when** you know *what* to do but keep not doing it, and starting feels heavy because of setup, hunting for things, or distractions in easy reach.

**This is NOT the fix when** you honestly don't know *how* to do the task (for example, you've never written an outreach message, or your offer is unclear). Then you need a skill lesson, not a tidier desk. It also won't help if your messages get sent but nobody replies. That's a message-quality or targeting problem.

## 2. Before you start
- **A Google account** for Google Sheets (free): https://sheets.google.com
- **Your self-hosted n8n** at flow.titanstudy.com (you already run it, so no extra cost). Only needed for the automatic version in step 3.6.
- **A password manager** (free): Bitwarden, https://bitwarden.com
- **A site blocker** (free), optional: LeechBlock NG for Firefox/Chrome, https://www.proginosko.com/leechblock/
- **A separate browser profile** (free, built into Chrome/Firefox): https://support.google.com/chrome/answer/2364824
- **The checklist** in `build/environment-checklist.md` and the n8n workflow in `build/n8n/workflow.json`.

**No money. No paid API key** (the n8n workflow only needs free Google OAuth credentials, which is the "Sign in with Google" permission n8n asks for). **No new server.**

## 3. Step-by-step
This is an IDEA lesson, so the steps are passes over your setup. Do them in order.

1. **Spot the friction (5 min).** Write down everything you have to do between "I sit down" and "the first message is sent". Every line that isn't *sending* is friction (anything that slows you down). Example: find leads, find their email, think of a hook, find the template, log in to Gmail.
2. **Spot the pulls (5 min).** Write down what grabbed your attention during your last work session: phone, Discord, YouTube, a trading dashboard, your bed.
3. **Remove the pulls physically.** Phone charger goes to another room, so the phone lives there while you work. Pick **one work spot** (desk, not bed).
4. **Remove the pulls digitally.** Make a **work browser profile** called "Agency". In it, log in only to Gmail, Google Sheets, n8n and your lead sources. Log *out* of YouTube, Discord and X there. Optional: add LeechBlock to block those sites 08:00-12:00.
5. **Make the good thing one click.** Make a Google Sheet with a `Leads` tab and columns `business_name | website | email | personal_hook | status | queued_for`. Save your outreach template as a Google Doc. Bookmark both, plus Gmail, in a folder called **"Outreach - open all"**.
6. **Prepare the night before.** Either by hand: every evening, pick 20 `new` rows, write a `personal_hook` for each, set `status` to `queued`. Or **automatically**: import `build/n8n/workflow.json` into n8n (instructions in `build/README.md`). At 21:00 it queues 20 leads and emails you the list. Before bed, spend 10 minutes filling in any missing hooks.
7. **Organise credentials.** Put every login (Gmail, n8n, lead tools, client accounts) into Bitwarden, named like `Agency - Gmail outreach`. Starting work should never begin with "what was that password".
8. **Borrow a better environment.** Post your daily outreach number (e.g. "20 sent, 1 reply") in the TRW chats. When building is normal in the room you spend time in, doing the work feels normal too.
9. **Run the checklist.** Use the *Start of session* block of `build/environment-checklist.md` before every outreach session for the next 7 days.

## 4. Testing
Ask yourself these after one week:
- **"From the moment I sat down, how many minutes until my first message was sent?"** Good is under 3 minutes. If it's over 10, there's still setup left in the morning. Move it to the night before.
- **"How many mornings did I send all 20?"** Good is 5 or more out of 7.
- **"What distracted me this week, and does it now take at least two extra steps to reach?"** If anything is still one tap away, it isn't fixed.
- **For the n8n version:** run it once with **Test workflow** using 4 fake rows marked `new`. Good output means those 4 rows now say `queued` with tomorrow's date in `queued_for`, and your inbox has an email titled `Outreach ready for 2026-..-.. (4 leads)` listing each one with its hook.

## 5. How this exact example was applied
**Before:**
- Lead hunting happened *in the morning*, mixed in with sending. Average 35 minutes before the first message.
- Leads lived in three places (a notes app, a scraped CSV, browser bookmarks).
- Laptop browser had Discord, YouTube, a Polymarket tab and n8n all logged in. Phone on the desk.
- Result: about 6 messages a day, on a good day.

**After:**
- **Google Sheet `Leads`**: one place, one row per business, `status` column (`new` → `queued` → `sent` → `replied`).
- **n8n workflow "Night-before outreach prep"** on flow.titanstudy.com:
  `Schedule Trigger (cron 0 21 * * *)` → `Google Sheets: Read all leads` → `Filter: status = new` → `Limit: 20` → splits to
  `Edit Fields (Set): status=queued, queued_for={{ $now.plus({days:1}).toFormat('yyyy-MM-dd') }}` → `Google Sheets: Update (match row_number)`
  and `Code: Build morning brief` → `Gmail: Send to myself`.
- Email that arrives at 21:00:
  > Outreach for 2026-12-13 is READY.
  > Before you start: phone in another room, Discord/YouTube closed, template open.
  > 1. Smith Dental | smithdental.co.uk | info@smithdental.co.uk
  >    Hook: Your booking form has no reply for 24h, an AI receptionist would close that gap.
  > ...
- **Browser profile "Agency"**: only Gmail, the Leads sheet, the template Doc and n8n. Discord, YouTube and Polymarket are logged out there.
- Phone charges in the hallway. Bitwarden holds every account under `Agency - ...`.
- Result: first message sent about 2 minutes after sitting down, and 20 a day becomes the default.

## 6. How YOU would apply it
1. What's the **first thing I have to do** before real work starts on my agency outreach (or TitanStudy, or my bots)? Can I do it the night before, or automate it?
2. Which **one distraction** cost me the most time this week? What's the extra step I can put in front of it today?
3. If I wanted to work on my Polymarket bot right now, how many seconds would it take to find the API keys and the right server? If it's over 30, where should they live?
4. Who and what am I taking in daily? Is building the "normal" in my feeds and chats, or is scrolling?
5. Where am I calling it a **discipline problem** when it's really a **setup problem**?

**When this is the wrong tool: if you don't know how to do the task, if your outreach gets sent but gets no replies, or if you're burnt out and need actual rest, rearranging your environment won't fix it. Also don't let "perfecting my setup" turn into the new distraction. Spend 30 minutes setting up once, then judge it by messages sent, not by how tidy the system looks.**

## 7. When you want to... actually do your daily work without fighting yourself
Steps:
1. Notice that the things closest to you are the things you end up doing.
2. Move the time-wasters far away: phone in another room, fun apps logged out or deleted, fun tabs closed.
3. Move the work right next to you: one desk, one folder of bookmarks that opens everything you need.
4. Get tomorrow's work ready tonight, so the morning starts with *doing*, not *getting ready*. Your computer can do the getting-ready for you while you sleep.
5. Keep all your passwords and accounts in one place, so you never have to go hunting.
6. Spend time around people who build things (like the TRW chats), so building feels normal.
7. Once a week, ask: "What pulled me away most?" and make that thing one step harder to reach.
