# HOW-TO - Map every way you sell TitanStudy online (not just ads)

Applying **What Is Digital Marketing** (Pope) to **TitanStudy (titanstudy.com)**.

## 1. What problem this solves
**Are you facing this?** TitanStudy has a working tutor and quiz site, but sign-ups are slow. Your gut says "I need to run ads," but you have no ad budget and no idea what a student is worth to you, so you do nothing. Or you post the odd TikTok, get a few views, and nobody signs up, so you decide "marketing doesn't work."

This lesson fixes the **thinking error** behind both. Digital marketing means selling to many people online, and paid ads are only one of at least five ways to do that. The method below gives you a **channel map**: a list of every way TitanStudy can reach many people online, with the exact point where each one turns attention into a sign-up or a payment.

**When it is the fix:** you're stuck, you think marketing means ads, or you have traffic but no sales and can't see why.
**When it is not the fix:** your product itself is broken (the quizzes don't load, the AI tutor gives bad answers) or nobody wants it. More attention on a bad product just sends more people away disappointed. Fix the product first.

## 2. Before you start
- **No money, no API key, no server needed** for the method itself.
- A notes app or the worksheet in this folder: `build/channel-map.md`.
- The scoring tool in this folder, `build/index.html`. Open it in any browser by double-clicking. It works offline and saves nothing online.
- Optional, free: **Google Search Console** (https://search.google.com/search-console) to see how many people find titanstudy.com through Google search. It costs nothing, but you have to prove you own the site by adding a DNS record (a setting at your domain provider).
- Optional, for the email step later: your self-hosted **n8n** at flow.titanstudy.com. You already run it, so it costs nothing extra.

## 3. Step-by-step
Treat it as five thinking passes. Each takes about 5 to 10 minutes.

1. **Write the definition at the top of the page:** "Digital marketing = selling TitanStudy to many people online = **capture attention → convert attention**." Keep it there so you stop drifting back to "marketing = ads."
2. **List the five mechanisms** from the lesson as rows: Paid ads, Organic content, Lead finder (lists of potential customers), Email, Website traffic. Add any extra ones you think of (YouTube, Discord, school partnerships, Reddit).
3. **For each row, fill in three boxes:**
   - *Attention:* where exactly do eyes come from? Name the platform and the type of post or list.
   - *Conversion point:* the single action that counts as a "sale". For TitanStudy that is a quiz sign-up, an email captured, or a paid plan.
   - *Status:* Not started, Running but not converting, or Working.
4. **Score each row** in `build/index.html`: reach (how many people it can touch), cost (money and hours), how fast you'll see results, and whether you already have a conversion point. The tool ranks them for you.
5. **Pick ONE channel to fix or start this week.** Choose the top-ranked one. If it says "no conversion point", build that first: a sign-up form, a free quiz, or an email capture. Do that before you bring in more attention.
6. **Write a one-line weekly number for it**, such as "TikTok → quiz sign-ups per week". If you can't count it, you can't tell whether it's working.

## 4. Testing
Ask yourself these four check questions. You did it right if the answer to each is yes:
- Can I name **at least four** ways TitanStudy can sell to many people online **without paying for ads**?
- Does **every** channel on my map have a named **conversion point**, the exact button or form where a visitor becomes a lead or a customer?
- Did I pick **one** channel to work on, not five?
- Do I have **one number** to check next week?

If you still catch yourself thinking "I can't grow until I have ad money," go back to step 2.

## 5. How this exact example was applied
**Before (the mental model):**
> "TitanStudy needs marketing → marketing means ads → no budget → wait."
> Channels actually in use: one TikTok account posting random clips. Conversion point: none. Videos link to the homepage, and the homepage asks people to "Sign up" with no reason given.

**After (channel map, filled in):**

| Mechanism | Attention (where eyes come from) | Conversion point | Status |
|---|---|---|---|
| Organic content | 30-second TikTok/Shorts: "Can you answer this GCSE maths question in 10 s?" | Link in bio → `titanstudy.com/quiz/gcse-maths-10` free quiz, with email asked for **to see your score** | Start (rank 1) |
| Website traffic | One quiz page per exam topic, so Google sends searches like "GCSE quadratics practice questions" | Same "see your score → enter email" gate | Start (rank 2) |
| Email | Every quiz taker's email | 3-email sequence ending in a 7-day free AI-tutor trial | Start after organic |
| Lead finder | List of local tutoring centres and school study clubs | Free class-wide quiz account → paid group plan | Later |
| Paid ads | Meta/TikTok ads to the best quiz page | Same quiz gate | **Only once organic shows a quiz-to-paid rate worth paying for** |

**The real build that came out of it (email row), in n8n at flow.titanstudy.com:**
1. **Webhook** node: `POST /webhook/quiz-finished`. The quiz page sends `{ email, quiz_id, score }`.
2. **Set** node: works out `topic` and a `weak_area` from the score.
3. **Google Sheets → Append Row** (or a **Postgres → Insert** node if TitanStudy uses a database). This saves the lead.
4. **Send Email** node (SMTP): "Your score: {{ $json.score }}/10, here are the 3 questions you missed."
5. **Wait** node, 2 days → **Send Email**: "Your AI tutor can explain {{ $json.weak_area }} step by step. Try it free for 7 days."

It is the same TitanStudy site, but now there are three free ways in (TikTok, Google, email). Each one ends at a clear point where a visitor becomes a lead, and ads are kept for later, once you know a sign-up is worth paying for.

## 6. How YOU would apply it
- Where does a visitor to titanstudy.com **become a lead today**? Can I point to the exact button?
- Which of the five mechanisms am I at **zero** on, and which of those costs **only time**?
- Am I adding attention to a channel that has **no conversion point**? Should I fix that first?
- What one-to-one thing do I do by hand, like explaining TitanStudy to each parent who messages, that a page or an email sequence could do **for many people at once**?
- If I spent £100 on ads tomorrow, do I know my quiz-to-paid rate well enough to say whether it would pay back?

**When this is the wrong tool: if TitanStudy has a broken quiz flow, an AI tutor that gives wrong answers, or no paid plan to sell yet, a channel map won't help. Fix the product and the checkout first. It is also the wrong lens for a single big deal, like pitching one school or one agency client. That's one-to-one *sales*, so use sales skills there, not marketing channels. And it isn't for your Polymarket bots, which have nothing to sell to the public.**

## 7. When you want to... get more people paying for TitanStudy without buying ads
1. **Step 1:** Remember: selling to one person is sales. Selling to lots of people at once online is digital marketing. Ads are just one way to do it.
2. **Step 2:** Write down every free way people could find TitanStudy: short videos, Google search, emails, lists of schools or tutoring centres, and so on.
3. **Step 3:** Next to each one, write the exact moment a person "says yes," such as entering their email to see a quiz score.
4. **Step 4:** If a way has no "says yes" moment, build one before trying to get more people there.
5. **Step 5:** Pick the single best one (the tool in `build/index.html` helps) and work only on that this week.
6. **Step 6:** Count one number every week, like "quiz emails collected." If it goes up, keep going. If not, change the post or the page, not the whole plan.
7. **Step 7:** Only think about paying for ads once you know roughly how many of those emails turn into paying students.
