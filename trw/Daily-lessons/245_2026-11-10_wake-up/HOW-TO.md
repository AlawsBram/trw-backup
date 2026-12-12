# HOW-TO - Turn your agency to-do list into a fight-camp checklist

Applying **Wake Up!** to **the student's AI-Automation agency (first fight: a working lead finder on n8n at flow.titanstudy.com)**.

## 1. What problem this solves
**Are you facing this?** You open your laptop meaning to "work on the agency". Two hours later you've tweaked a TitanStudy tutor prompt, checked your Polymarket bot, watched half a lesson and renamed some n8n nodes. You haven't found a single business to sell to. The list you wrote that morning says "work on agency, outreach, make first client", and none of those can be ticked off today.

**This is the fix when:** you're putting in hours but can't name what moved forward, your list has vague lines on it, or you keep skipping something important because it lives only in your head.

**This is not the fix when:** you already have a sharp list and just aren't doing it. That's a discipline or energy problem, not a checklist problem. It's also not the fix when you're blocked on a real technical question (an n8n node keeps erroring). Go and get help with that instead of rewriting your list.

## 2. Before you start
- **Paper, Notes app, or the build tool in this folder:** `build/index.html` (the "Fight Camp Checklist" auditor). Open it in any browser. It's free, offline, needs no account, no API key and no server.
- **A copy of the template:** `build/fight-camp-checklist.md`.
- **For the worked example only (section 5):**
  - Your self-hosted n8n: https://flow.titanstudy.com (already running, no extra cost)
  - A Google account for Google Sheets: https://sheets.google.com (free)
  - Optional lead source with a free tier: Apify, https://apify.com (gives free monthly credit, needs an API token). The Google Places API (https://developers.google.com/maps/documentation/places/web-service) is another option, but it needs an API key with billing turned on. Google gives free monthly credit, but you still have to add a card.

The method costs nothing. You only need money or keys if your *rounds* involve paid tools.

## 3. Step-by-step
This is an IDEA lesson, so the steps are thinking passes you do in order.

1. **Write the goal (the belt).** One line, far away is fine: "Agency makes its first £1,000 from an AI system."
2. **Name the current fight (the objective).** Ask yourself: what stage am I actually at? If you have no list of businesses to contact, your fight is "**Working lead finder that puts 20+ qualified businesses into a Google Sheet**." Write it at the top of today's list. If you can't name it, stop here and decide. Nothing else works without this.
3. **Brain-dump today's list** exactly as you normally would. Don't filter yet.
4. **Gloves-off pass.** Cross out anything too obvious to need writing: "wake up", "open laptop", "check Discord".
5. **Belt pass.** Find anything too big to finish today ("make first money", "work on business", "do outreach"). Replace each one with the *next round*, a piece you can finish in one session.
6. **Pointing pass.** For each remaining line ask: "Does this get me closer to *this* fight?" Tuning the TitanStudy quiz prompt doesn't help the lead-finder fight, so move it to a separate maintenance slot or drop it.
7. **Finish-line pass.** Rewrite each item so it has a visible "done": a number, a file, a sent message. "Build scraper" becomes "n8n workflow runs once and writes 10 rows to the Leads sheet."
8. **Non-negotiables pass.** Add the small daily things you keep forgetting (Pope forgot his daily lesson). Example: "Watch today's daily lesson and write the notes."
9. **Cap it.** 3 to 6 rounds is plenty. If you can't do them all today, the rounds are too big. Split them.
10. **When the fight is won, open a new camp.** Lead finder works? New fight: "Send 20 personalised outreach messages." Write a fresh list. Don't bolt it onto the old one.

## 4. Testing
Ask yourself these about the finished list. Every answer should be yes:
- Can I say my **current fight in one sentence**, and is it written at the top?
- Could a stranger read each item and **tell at 6pm whether it's done**?
- Is every item **finishable today**?
- Is there **zero** "gloves-on" filler and **zero** "belt" items?
- If I did *only* this list today, would I be **measurably closer to winning the fight** tonight?

To check it in practice: at the end of the day, count ticked items. If you keep ticking under half, your rounds are too big. If you tick them all but the fight never gets closer, your rounds aren't pointing at it.

`build/index.html` runs most of these checks for you. It flags filler words, too-big words and items with no number or finish line.

## 5. How this exact example was applied
**The real project:** the agency's first fight, a lead finder built in n8n on flow.titanstudy.com that fills a Google Sheet with local businesses (for example, dental clinics in one city) that could buy an AI receptionist or booking automation.

**Before (a real-looking "list of nothing"):**
```
- Wake up early
- Gym
- Work on agency
- Learn n8n more
- Do outreach
- Fix TitanStudy quiz prompt
- Make first client
```
What's wrong with it: "wake up" and "gym" are gloves-on items. "Work on agency", "do outreach" and "make first client" are belt items. "Learn n8n more" has no finish line. The TitanStudy prompt fix doesn't point at this fight. Nothing here tells you what to do at 9am.

**After (fight-camp checklist):**
```
GOAL (belt):   First paying agency client
FIGHT (now):   Lead finder that writes 20+ qualified dental clinics into a Google Sheet

ROUNDS TODAY
1. Finish the campus lead-finder lesson and write 5 bullet notes on how it works.  -> done = notes saved
2. In n8n, build v1: Manual Trigger -> HTTP Request (Apify "Google Maps Scraper" actor,
   search "dentist Manchester", max 10 results) -> Edit Fields (Set) keeping
   name, website, phone, rating, reviewsCount -> Google Sheets "Append row" into tab "Leads".
   -> done = workflow runs once with no red nodes
3. Test it on 10 leads: open each website, mark column "Fit" = Y/N
   (Y = no online booking or slow reply).  -> done = 10 rows marked
4. Add a Filter node: keep rows where website is not empty and rating >= 4.0.  -> done = rerun gives only filtered rows
5. Daily lesson: watch + notes.  -> done = notes.md saved
```
Every line is small enough to finish today, has a finish line you can check, and points at the lead-finder fight. Gym and sleep still happen; they're just not on the work list. The TitanStudy prompt fix goes into its own maintenance slot.

**Next camp (after the fight is won):** once the sheet reliably fills with 20+ "Fit = Y" rows, the new fight is "send 20 personalised outreach messages". The new rounds: write 1 outreach template, personalise 10 messages using the Fit notes, send 10, log replies in the sheet.

## 6. How YOU would apply it
- What is the **one fight** I'm in right now? Can I say it in a sentence without saying "money"?
- Which items on my current list would a boxer call **"putting on gloves"**, and which are **"win the belt"**?
- For each item: **what will I be able to point at tonight** to prove it's done?
- Am I hiding from the hard round (building and testing the lead finder) by doing comfortable side work (tuning bots, polishing TitanStudy)?
- Have I **already won** my current fight without noticing, so it's time to start a new camp?

**When this is the wrong tool: if you're still choosing your goal or business model, a fight-camp checklist just makes you efficient in a random direction, so finish the campus learning first. It's also the wrong tool for creative or exploratory work (researching a new Polymarket strategy where you don't yet know what "done" looks like), where a time-box ("90 minutes exploring X, write 3 findings") fits better than a finish-line task. And if your list is already sharp but you don't do it, rewriting it again is procrastination.**

## 7. When you want to... make a to-do list that actually gets you somewhere
Step 1. Write down the big thing you want, like getting your first customer.
Step 2. Ask: "What's the one thing I need to have working before that can happen?" That's your current fight. Write it at the top.
Step 3. Write everything you want to do today.
Step 4. Cross out anything you'd do anyway, like waking up.
Step 5. Cross out anything too big to finish today, and write the first small piece of it instead.
Step 6. Cross out anything that doesn't help with your current fight.
Step 7. Make each remaining line end with something you can see, like "10 rows in the sheet" or "message sent".
Step 8. Keep it to 3 to 6 lines and do them.
Step 9. When your current fight is done, start a new list for the next fight.
