# HOW-TO - Run a "brain first, AI second" loop and prove it on a discovery call
Applying *Stay Human AND Don't Outsource Your Brain Power* to your AI-Automation agency work (client outreach and discovery calls with business owners).

## 1. What problem this solves
**Are you facing this?** You have an outreach list and a few replies from local businesses, maybe a dentist or a gym, and one has agreed to a call. You've got 40 saved Claude chats about "how to run a discovery call", an AI-written call script and an AI-written offer. But when you picture the owner saying *"We already tried a chatbot and it was useless, why would yours be different?"*, your mind goes blank, because you never actually thought it through. Claude did. Or you find you're reading lesson summaries (like this study pack) instead of listening to the lessons, and nothing sticks.

**This is the fix when** your problem is *you can't do it without the AI open*: you can't explain your own offer, can't think of questions on the spot, or freeze when something goes off-script.

**This is NOT the fix when** the problem is real lack of information (you don't know the niche's software → go research it, AI is great for that), or plain busywork (formatting a lead list, writing n8n boilerplate). Automating dull, low-skill work *is* leverage. That's the whole business you're selling.

## 2. Before you start
- **A paper notebook or a blank text file.** Free. Paper is better, because there's no AI autocomplete in it.
- **A timer**: your phone is fine.
- **The lesson audio itself**: `audio.mp3` in this folder (2 min 16 s). Listen to it *before* reading the notes.
- **Claude** (https://claude.ai) or **ChatGPT** (https://chatgpt.com), free tier. Only used in the *second* pass, as a sparring partner.
- **The two asset files** in `build/`: `brain-first-protocol.md` and `discovery-call-drill.md`.
- **Optional:** a friend or family member to play the business owner, or a phone voice recorder.

No money, no API key, no server needed.

## 3. Step-by-step
This is the method, done in passes. The order is the whole point: **your brain goes first, AI goes second.**

1. **Hear it raw.** For every lesson (including this one), listen to the audio with no notes open. Afterwards, write **3 lines from memory**: the main idea, one thing that hit you, one action. This takes 3 minutes. Only *then* open notes.md and compare. Whatever you missed is the stuff to re-listen to.
2. **Pick one real agency task for this week.** Example: *"Prepare for a discovery call with a dental clinic that replied to my outreach."*
3. **Brain pass (no AI, 20 minutes on a timer).** On paper, write:
   - What I think their **top 3 problems** are (missed calls? no-shows? slow replies to Instagram DMs?).
   - **5 questions** I'll ask to find out which one actually hurts (written in my own words).
   - **What I'd offer** if problem #1 turns out true, and roughly why it's worth money to them.
   - **2 objections** they might throw at me, and my answer.
4. **AI sparring pass (AI challenges, it doesn't write).** Paste *your* page into Claude with the sparring prompt from `build/brain-first-protocol.md`. It's told to **attack and question** your thinking, *not* to rewrite it. It will point out blind spots, like *"you never asked how many calls they miss per week, so you can't put a price on the problem."*
5. **Rewrite it yourself.** Take the AI's critiques and update your page **by hand, in your own words**. If you copy-paste the AI's sentence, you skipped the rep.
6. **No-laptop rehearsal.** Close the laptop. Do the call drill in `build/discovery-call-drill.md`: a friend (or you, recording yourself) plays the owner and throws curveballs from the drill's list. You answer out loud with no notes except your 5 questions.
7. **Real call, no AI in the room.** On the actual call, have only your hand-written question page. No Claude tab, no live "AI copilot".
8. **Debrief within 10 minutes of hanging up.** Write from memory: what the real problem was, what surprised you, where you froze. *Then* you may use AI to help turn your debrief into a proposal draft, because now you are the one who understands the client and AI is just speeding up the typing.

## 4. Testing
Ask yourself these, honestly:
- **"Could I explain this to the client with the laptop closed?"** If yes, you used AI as leverage. If no, you outsourced it.
- **"Did my first draft exist before the AI saw anything?"** Check your notebook. The brain pass page should be dated before the Claude chat.
- **"When the owner went off-script, did I have something to say?"** Count your freezes in the debrief. The number should go down call after call.
- **The outage test:** "If Claude were down tomorrow, could I still book, run and close this call?" A yes means you're leveraged, not dependent.
- **Lesson test:** a week later, can you say this lesson's one idea from memory? (*"AI multiplies a brain that's switched on; it can't replace switching it on."*)

## 5. How this exact example was applied
**The task:** discovery call prep for a local dental clinic that replied to a cold email from your agency.

**Before (outsourced brain):**
- Prompt used: *"Write me a discovery call script for a dental clinic and what AI automation to sell them."*
- Result: a 2-page generic script with 14 questions and a pitch for "an AI receptionist chatbot + automated review requests + AI marketing", all at once.
- On the mock call, the "owner" said *"Our front desk answers everything, we don't need a robot."* You had no idea how to respond because you'd never thought about *why* a dental clinic would want this. You went back to the script and read the next question. The call died.

**After (brain first, AI second):**
- **Brain pass (20 min, paper):** guessed problems: (1) missed calls after 5 pm and at lunch, which means lost new-patient bookings; (2) no-shows; (3) few Google reviews. Wrote 5 questions in my own words, e.g. *"Roughly how many calls go to voicemail in a week?"* and *"What's one new patient worth to you over a year?"* Planned offer: if (1) is true, set up a missed-call → instant SMS reply → booking link automation, built in n8n (Webhook node from their phone provider, e.g. Twilio's missed-call webhook → IF node "call status = no-answer" → Twilio "Send SMS" node with the booking link → Google Sheets node to log the lead).
- **AI sparring pass:** pasted the page with the sparring prompt. Claude's challenges: *"You assume the front desk misses calls. Ask what happens at lunch and after hours, not 'do you miss calls' (they'll say no)."* and *"You haven't asked who would reply to the SMS conversations."* Rewrote both questions by hand.
- **Rehearsal:** a friend played the owner and said "our front desk answers everything". This time the answer was ready, in my own words: *"Totally fair. What happens to a call at 12:30 or 6 pm?"*
- **Result:** you go into the call with 5 questions you *understand*, one focused offer, and the ability to follow the conversation wherever it goes. The proposal is written *after* the call, with AI help, from your own debrief.

## 6. How YOU would apply it
1. Which part of my agency work could I **not** do today if AI were switched off: outreach messages, call questions, pricing, explaining n8n flows? That's the next muscle to train.
2. In my last 10 AI chats, how many started with **my own attempt** pasted in, rather than "write me…"?
3. Can I explain my main offer, and why it's worth the price, out loud in 60 seconds without notes?
4. Am I reading these AI study packs **instead of** listening to the lessons, or **after** I've formed my own take?
5. When I build a client automation, could I rebuild its core from a blank n8n canvas and explain every node?

**When this is the wrong tool: don't apply "do it yourself first" to pure busywork that builds no skill you need, like cleaning a CSV of leads, reformatting a proposal, writing repetitive boilerplate, or translating a message you already wrote. Automate that freely; it's what you sell to clients. Also, don't use it as an excuse to avoid AI for research on a niche you know nothing about. Researching fast with AI is leverage. The rule only applies to the skills you're here to grow: thinking, understanding a client, deciding, and communicating.**

## 7. When you want to... use AI without letting it think for you
1. **Step 1:** Before using AI on anything important, take 10–20 minutes and write down your own answer on paper first, even if it's rough.
2. **Step 2:** Then show your answer to the AI and ask it to find the holes, **not** to write a better version.
3. **Step 3:** Fix the holes yourself, in your own words.
4. **Step 4:** Practise saying it out loud with the computer closed, like you're talking to a real customer.
5. **Step 5:** When you watch a lesson, listen to it yourself first and write 3 lines about it before you read anyone's (or any AI's) summary.
6. **Step 6:** Let AI do boring, repetitive jobs as much as you like. Just never the thinking you're trying to get good at.
