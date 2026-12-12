# HOW-TO - Walk your website as a customer and find where they get stuck
Applying How To Find Website Frictions to TitanStudy (titanstudy.com) - the student's own tutoring and quiz website.

## 1. What problem this solves
**Are you facing this?** People visit titanstudy.com, maybe a parent looking for a tutor or a student looking for quizzes, and then... nothing. Few sign-ups, few booked sessions, and you don't know why. You've stared at the site so long it all "looks fine" to you, because you know where everything is.

This lesson fixes that blindness. Instead of checking the site like its builder ("is the code clean, does the menu work?"), you walk it like a stranger who wants to buy, and you write down the exact moment you hesitate, get confused, or give up. Those moments are the **frictions** (anything that slows down, confuses or stops the customer from taking the next step).

**It IS the fix when:** people arrive but don't sign up, book, or pay. **It is NOT the fix when:** nobody is arriving at all (that's a traffic / marketing problem), or the site is literally broken (a bug fix, not a friction audit). It also doesn't replace real data - it tells you where to look, analytics tell you how big the leak is.

The same skill is exactly what you'll sell to agency clients later (website rebuild offers), so TitanStudy is your free practice ground.

## 2. Before you start
- **A browser in private/incognito mode** (so you see the site like a first-time visitor, not logged in). Free.
- **Your phone** - most parents and students will see TitanStudy on mobile first. Free.
- **A timer** (phone stopwatch) for the 5-second test. Free.
- **The worksheet in this lesson:** `build/customer-journey-walk.md` (print it or copy it into a note).
- **Optional:** someone who has never seen TitanStudy (a friend, cousin, classmate) - fresh eyes find frictions you can't.
- **Optional, free:** Microsoft Clarity (https://clarity.microsoft.com) to watch anonymous recordings of real visitors and see where they rage-click or leave. Google PageSpeed Insights (https://pagespeed.web.dev) to check if slow loading is a friction.
- **Optional:** the AI prompt in `build/friction-finder-prompt.md`, pasted into any free chatbot (Claude at https://claude.ai or similar) with screenshots.

No money, no API key, no server needed.

## 3. Step-by-step
1. **Pick ONE customer and ONE goal.** Write it at the top of the worksheet. Example: "A worried parent of a Year 10 student, on their phone, wants to book a maths tutor before exams." Don't audit "the whole site" - audit one journey.
2. **Pick where they really arrive.** Not always the homepage. It might be a Google result, an Instagram link, or a quiz page someone shared. Start there.
3. **Do the 5-second test.** Open the page in incognito on your phone, look for 5 seconds, then look away. Write: What does this site do? Who is it for? What should I click next? If you can't answer all three, that's friction #1.
4. **Walk the journey out loud.** Try to complete the goal. Say every thought: "Where's the price?", "Is this tutor real?", "Why do I need to make an account first?" Write down every pause, every back-button, every "hmm".
5. **Count the steps.** Clicks + form fields + pages from landing to done (booked/paid/signed up). Write the number.
6. **Ask the professor's six questions** at each step: Can I book easily? Is there a clear CTA (call-to-action button)? Do I know what to do in 5 seconds? Can I find pricing? Do I trust this? Can I get my question answered?
7. **Repeat with a second customer** (e.g. "a 15-year-old student who wants free practice quizzes"). Different customer, different frictions.
8. **Context pass.** For each friction, ask: "Does this actually lose TitanStudy money / sign-ups for THIS customer?" Score damage 1-3. A missing FAQ may not matter for free quizzes but kills paid tutoring bookings.
9. **Rank and fix the top 1-3** only. Highest damage, easiest fix first. Change one thing at a time so you know what worked.
10. **(Optional) Hand it to a stranger** and watch them do step 4 without helping. Where they get stuck beats where you think they'll get stuck.

## 4. Testing
Ask yourself: **"Did I write down moments where I got stuck - or did I just tick off items from a list?"** If your notes say "weak CTA, no FAQ" with no story of when and why you got stuck, you slipped back into checklist mode. Good notes read like: "On mobile, after the hero, I scrolled 3 screens and still didn't know if tutoring is online or in-person, so I'd leave."

Second check: **"Could I explain why this friction costs TitanStudy money for this specific customer?"** If not, it's probably low priority.

Real-world check after fixing: in 1-2 weeks, have bookings/sign-ups per visitor gone up (Clarity or your analytics), and does a fresh stranger now finish the journey without asking you anything?

## 5. How this exact example was applied
*Note: this is a worked example of the method. The "before" is a typical tutoring-site pattern - walk your real titanstudy.com to replace it with what you actually see.*

**Customer:** a parent on their phone, from a Google search "GCSE maths tutor online", wants to book a trial session tonight.

**BEFORE (the walk, written as the parent):**
1. Land on the homepage. Big heading: "Learn smarter with TitanStudy". 5-second test fails - is this an app, a quiz site, or tutoring? I don't know.
2. The top button says "Get started". Started with what? I tap it - it asks me to create an account. I just wanted to see prices. *Friction: forced sign-up before value.*
3. I go back and scroll looking for "Tutoring". It's in the hamburger menu under "Services". *Friction: the thing I came for is hidden.*
4. Tutoring page: no price, just "Contact us". I won't email a stranger at 10pm and wait. *Friction: no pricing.*
5. No tutor photos, no reviews, no results. Is my kid safe with this person? *Friction: no trust.*
6. Question: "Is it online or in-person? What exam board?" No FAQ. *Friction: unanswered question.* I leave and book someone on a marketplace.
Steps to book: impossible without emailing. Journey broken at step 2, 4 and 5.

**Context pass:** for a parent paying for tutoring, pricing + trust are the money leaks (score 3). The vague heading is a 2. Forced account sign-up matters less for students doing free quizzes, but is a 3 for parents.

**AFTER (top 3 fixes):**
- Homepage hero rewritten: "Online GCSE & A-level tutoring + free practice quizzes" with two clear CTAs: **"Book a free 15-min trial"** (parents) and **"Try a free quiz"** (students).
- Tutoring page shows "from £X/hour", 3 parent reviews, tutor photo + qualifications, and a 5-question FAQ (online? exam boards? cancel? safeguarding? how do sessions work?).
- "Book a free trial" opens a booking calendar (e.g. Cal.com, free at https://cal.com) directly - no account needed. The booking fires a webhook into your n8n at flow.titanstudy.com (Webhook node -> Gmail node confirmation -> Google Sheets node to log the lead), so no booking gets lost.
Steps to book: 3 taps, no email, at 10pm.

## 6. How YOU would apply it
- Who is my **most valuable** visitor on TitanStudy, and have I ever walked the site as them, on their device, from where they actually arrive?
- Within 5 seconds of landing, would a stranger know what TitanStudy does and what to click? (Test it on a real stranger, not yourself.)
- Where in my journey do I make people **do work before they get value** (sign up, email, wait)?
- Can a parent find a price and a reason to trust me without contacting me?
- Of the frictions I found, which one is actually **costing me sign-ups or money** - and which just annoys me as the builder?

**When this is the wrong tool: if almost no one visits the site, fixing frictions won't help - you have a traffic problem, so work on marketing, SEO or outreach first. If the site is broken (pages erroring, payments failing), fix the bug first. And don't use a customer walk as your only evidence when you already have real data: if Clarity recordings or analytics show exactly where people drop, trust those over your guesses and use the walk to understand WHY they drop.**

## 7. When you want to... find out why people visit your website but don't buy
1. Step 1: Pretend you are a brand-new customer who has never seen the site. Pick one goal, like "book a lesson".
2. Step 2: Open the site on your phone in private mode, starting where real people arrive.
3. Step 3: Look for 5 seconds. Do you know what this is and what to press next? If not, write it down.
4. Step 4: Try to reach your goal. Every time you pause, feel confused, or want to leave, write down exactly where and why.
5. Step 5: Check: could you find the price? Do you trust them? Could you get your question answered? Was there a clear button to go forward?
6. Step 6: For each problem, ask "would this actually make this customer give up?" Keep only the ones that would.
7. Step 7: Fix the worst one or two, then get a friend who's never seen the site to try. If they get through without asking you anything, it worked.
