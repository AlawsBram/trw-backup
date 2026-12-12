# HOW-TO - Turn your outreach into market research and fix your offer with evidence
Applying "I'm Sure That's What They Want" to your AI-Automation agency outreach (selling AI systems to local businesses).

## 1. What problem this solves
**Are you facing this?** You've watched the offer lessons, written a pitch for an "AI system" for some niche (say, dental clinics), polished the price, maybe built half a demo in n8n on flow.titanstudy.com... and you still haven't sent it to many real owners. Or you *have* sent some, got a few "no thanks", and your reaction was to go back and study more or drop the price, without really knowing why they said no.

This lesson is the fix when:
- you are **guessing** what businesses want, how much they'll pay or which problem hurts most;
- you keep **rewriting the offer in your head** instead of testing it;
- you get rejections but **don't record why**.

It is **not** the fix when:
- you have no offer or demo at all yet. Do the basics first (pick a niche, make a rough prototype), *then* use this;
- you already have plenty of conversations and your problem is closing or delivery. That's a sales-skills or build-quality problem, not a "learn what the market wants" problem;
- you're getting zero replies at all. Then the problem is your outreach message or targeting (fix that first, because you need conversations before you can learn from them).

## 2. Before you start
All free. **No money, no API key, no server needed.**
- The **Market Feedback Log** tool in this folder: `build/index.html`. Open it in any browser (double-click). It saves to your browser only (localStorage, which is the browser's built-in little storage box), so nothing leaves your computer.
- Or, if you prefer a spreadsheet: `build/feedback-log-template.csv`. Import into Google Sheets (https://sheets.google.com, needs a free Google account).
- The question script and review checklist: `build/conversation-research-kit.md`.
- Wherever you do outreach already: email, Instagram DMs, LinkedIn (https://www.linkedin.com), phone, or walking in.
- Optional: your rough demo (a Loom video, https://www.loom.com, free tier is fine, or a half-working n8n flow). It does **not** need to work fully.

## 3. Step-by-step
This is an IDEA lesson, so the steps are a method you repeat in loops.

1. **Write down your guesses first.** Before any calls, open the tool's "My assumptions" box and write 3 lines:
   - *"The benefit they'll care about most is ___."*
   - *"They'll pay about ___ per month."*
   - *"Their biggest money-losing problem is ___."*
   This matters. If you don't write the guess down, you'll later pretend you "knew it all along" and learn nothing.
2. **Make the smallest thing you can show.** A 60-second screen recording, a mock-up screenshot, or a one-paragraph description. "Not even functional" is fine. It only has to start a conversation.
3. **Set a batch size of 10 conversations** in one niche. Not 2 (too few to see a pattern), not 100 (too slow to adjust).
4. **In each conversation, ask more than you pitch.** Use the questions in `conversation-research-kit.md`, e.g. *"What's the most annoying thing that eats your staff's time every week?"* and *"What does a missed booking cost you?"*
5. **Log every conversation straight after it ends** (within 5 minutes, before you forget). For each one record:
   - the outcome (interested / maybe / no / ghosted);
   - **their exact words** for any objection (the reason they gave for not wanting it);
   - **questions they asked you**;
   - **problems they mentioned that you didn't pitch**;
   - whether they reacted to your headline benefit (yes / no).
6. **After 10, run the review.** The tool counts it for you. Look at:
   - How many reacted to your headline benefit? (If under 3 of 10, your headline is wrong.)
   - How many *actually said* price? (Not how many you *felt* were worried about price.)
   - Which unpitched problem came up the most? That is your strongest candidate for the new offer.
7. **Change ONE thing** based on the strongest signal: the headline, the problem you lead with, the price, or the niche. Only one, so you know what caused any difference.
8. **Go again.** Next batch of 10. Compare the new numbers to the old ones.
9. **Every 3 batches, re-read your original assumptions.** Note which ones were wrong. That's your brain "calibrating" (your gut is getting more accurate).

## 4. Testing
Ask yourself these to check you did it right:
- **"Can I point to a written note from a real prospect for every change I made to my offer?"** If a change came from your own head, it's still wishful thinking.
- **"Did my numbers move between batch 1 and batch 2?"** e.g. more "interested" replies, or more people reacting to the headline. If yes, the loop is working. If not, change a *different* single thing.
- **"Do I know the #1 reason people said no, in their words?"** If you can't answer, your logging is too vague.
- **"Was I surprised by anything?"** If nothing surprised you after 10 real conversations, you probably weren't listening, only pitching.

Good output looks like this: the tool's summary shows something like *"Headline reacted to: 1/10 · Price said: 1/10 · Top unpitched problem: no-shows (6)"*, and you can name the one change you'll test next.

## 5. How this exact example was applied
**Real project:** your AI-Automation agency, niche = small dental clinics, built and hosted with your self-hosted n8n at flow.titanstudy.com.
*(The numbers below are a worked example showing how the method plays out, not results from real calls.)*

**Before (the "I'm sure that's what they want" offer):**
> "I build a 24/7 AI chatbot for your website that answers patient FAQs instantly. €300/month."
Demo: an n8n flow using **Webhook** → **AI Agent** (OpenAI Chat Model) → **Respond to Webhook**, answering "What are your opening hours?"
Assumptions written down: *(1) They care about 24/7 answers. (2) Price will be the main objection. (3) Their biggest problem is too many phone questions.*

**Batch 1, 10 conversations (email plus 3 phone calls), logged in `build/index.html`:**
| Signal | Count |
|---|---|
| Reacted to "24/7 chatbot" | 1 / 10 |
| Actually mentioned price | 1 / 10 |
| Mentioned **no-shows / last-minute cancellations** (unpitched) | 6 / 10 |
| "We already have a receptionist for questions" | 3 / 10 |
| Asked "Does it work with our booking system?" | 4 / 10 |

Exact quotes logged: *"Questions aren't the issue. Empty chairs are."* · *"If someone cancels at 8am that slot is just dead money."*

**What the evidence said:** all three assumptions were wrong. Price wasn't the objection, FAQs weren't the pain, and the 24/7 benefit landed with almost nobody. The money leak was **empty appointment slots**.

**After (one change: the problem you lead with):**
> "When a patient cancels last-minute, my system automatically texts your waitlist and fills the slot, usually before your receptionist notices. One recovered appointment a week pays for it."
New prototype in n8n (still rough is fine):
- **Schedule Trigger** (every morning at 7:00) → **Google Calendar** node (get tomorrow's events) → **Twilio** node (SMS reminder: "Reply C to cancel")
- **Twilio Trigger / Webhook** (incoming SMS) → **IF** node (`message == "C"`) → **Google Sheets** node (read waitlist) → **Twilio** node (text the first 3 waitlist patients: "A slot opened at 10:30 tomorrow, reply YES to take it").

Batch 2 is then logged the same way, and you compare "interested" counts between batch 1 and batch 2. The pitch changed because of what owners said, not because of another course.

## 6. How YOU would apply it
- **What's the one benefit I'm *sure* my niche wants, and how many real owners have actually reacted to it?**
- **When someone said no, did I write down their exact words, or my interpretation?**
- **What problem do prospects keep bringing up that isn't in my offer at all?**
- **Is my prototype "good enough to start a conversation" today, or am I hiding behind "it's not ready yet"?**
- **What single thing will I change for the next 10 conversations, and which logged quotes justify it?**

**When this is the wrong tool:** Don't use "go ask the market" as an excuse to skip the basics: you still need a niche, a clear message and a rough demo before talking to anyone. Don't apply it to things the market can't judge, like legal compliance, data security or whether your n8n flow is actually built safely; those need you to do your homework properly. Don't change your whole offer after 2 conversations: tiny samples are noise. And if you're getting no replies at all, the issue is your outreach itself (targeting, subject line, message), so fix that before trying to learn about the offer.

## 7. When you want to... find out what customers really want instead of guessing
Step 1. Write down what you *think* customers want, what you think they'll pay, and what you think their biggest problem is.
Step 2. Make a rough, simple version of what you're selling, just enough to show someone. It doesn't need to work properly.
Step 3. Talk to 10 real people who could buy it. Ask about their problems more than you talk about your thing.
Step 4. Right after each chat, write down what they said, in their exact words: what they liked, what they asked, why they said no.
Step 5. After 10 chats, count: how many cared about your main point? How many actually said "too expensive"? What problem came up the most that you didn't mention?
Step 6. Change one thing about your offer based on those counts.
Step 7. Talk to 10 more people. See if it went better. Keep repeating. Each round you're guessing less and knowing more.
