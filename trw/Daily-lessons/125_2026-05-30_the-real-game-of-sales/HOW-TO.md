# HOW-TO - Run a discovery call that makes the prospect feel their own pain
Applying *The Real Game Of Sales* to your AI-Automation agency (selling AI systems like lead follow-up and booking automations to local businesses).

## 1. What problem this solves
**Are you facing this?** You get a business owner on a call (a dentist, a roofer, a gym), you explain your AI automation clearly - "it replies to every lead in 60 seconds, books them into your calendar, runs on n8n" - and they nod, say "sounds cool, send me some info", and then go silent. Or they hit you with "too expensive" / "I need to think about it". You start thinking your offer or your price is the problem.

Usually it isn't. You pitched before they felt the problem. This fix is for **any live sales conversation** (call, Zoom, in-person, or a DM back-and-forth once they've replied).

**This is the fix when:** people are interested but don't buy, you get lots of objections, or your calls are mostly you talking.
**This is NOT the fix when:** nobody is booking calls at all (that's an outreach/lead-gen problem), or the business genuinely has no real pain you can solve (then the honest answer is to walk away, not to dig harder).

## 2. Before you start
- **No money, no API key, no server needed.** This is a talking method.
- The discovery script: `build/discovery-call-script.md` (in this folder) - print it or keep it open on a second screen.
- The pain calculator: `build/pain-calculator.html` - open it in any browser (double-click it). Works offline, nothing is sent anywhere.
- A free notes place: Google Docs (https://docs.google.com) or Notion (https://www.notion.so).
- Optional: a free call recorder so you can review yourself - Zoom free (https://zoom.us) or Google Meet (https://meet.google.com) with the prospect's permission.

## 3. Step-by-step
1. **Before the call, guess their likely pain.** Look at their website and Google reviews for 5 minutes. Write down 2 guesses, e.g. "slow replies to enquiries", "missed calls after 5pm".
2. **Open with a frame, not a pitch.** Say: "Before I tell you anything about what I do, can I ask a few questions about how things run now? If it turns out I can't help, I'll tell you." This gives you permission to diagnose.
3. **Find the pain (the "where does it hurt").** Ask open questions: "Walk me through what happens when a new lead comes in." "Where does it get messy?" Keep asking "what do you mean by that?" until they describe a specific, real problem.
4. **Ask "how long".** "How long has this been going on?" Long = the pain is real and they've failed to fix it alone.
5. **Quantify - time.** "Roughly how many hours a week do you or your staff spend on this?" Write the number down.
6. **Quantify - money.** "How many leads a month do you think slip through? What's one customer worth to you?" Type their numbers into the pain calculator. Read the result back to them: "So, using your numbers, that's roughly $X a month - about $Y a year. Does that sound right?"
7. **Ask the 12-month question.** "If nothing changes for the next 12 months, what happens?" Then be quiet. Let them answer fully.
8. **Ask the emotional question.** "How does that feel, knowing that?" or "What would it mean for you if that was fixed?" This is where they start buying relief.
9. **Qualify.** "Is fixing this a priority right now, or a 'someday' thing?" "Who else decides on this?" If it's not a priority, don't pitch - book a follow-up or walk away.
10. **Only now, pitch - in their words.** "You said you're losing about 20 leads a month and around $4,000. What I build makes sure every enquiry gets a reply in under a minute and gets booked..." Tie every part of the offer to a pain they told you. No features list.
11. **After the call, review.** Fill in the "after-call check" at the bottom of the script.

## 4. Testing
Ask yourself after every call:
- **"Did the prospect say the cost of the problem out loud, in a number, before I mentioned my price?"** If yes, you did it right. If you said the number and they just agreed weakly, you led them too much - next time ask, don't tell.
- Did they talk for most of the call (aim for them 70%, you 30%)?
- Did they ask *you* "so how does it work / what does it cost?" before you offered? That's the "begging" signal the lesson describes.
- Were objections fewer than before? Track it: write "objections: 0/1/2/3" for each call in a simple list. Over 5-10 calls, the number should drop.

## 5. How this exact example was applied
**Prospect:** a local dental clinic you found via outreach. You sell an "instant lead reply + booking" system: website form / Facebook lead form -> **n8n Webhook** node -> **OpenAI** (or Anthropic) node writes a personal reply -> **Twilio** node sends an SMS -> **Google Calendar** node offers a slot.

**Before (pitch-first call):**
> "Hi Dr. Lee, I build AI automations. When someone fills your contact form, my n8n workflow uses GPT to send them an SMS in 60 seconds and books them into Google Calendar. It's $1,500 setup and $300 a month."
> Dr. Lee: "Interesting... send me an email and I'll have a look." (Never replies.)

**After (discovery-first call):**
> You: "Walk me through what happens when someone fills in the form on your site."
> Dr. Lee: "It goes to the reception inbox. They call back when they get a chance."
> You: "How long does that usually take?" - "Same day, sometimes next day. Busy days, longer."
> You: "How many enquiries a month, roughly?" - "Maybe 80."
> You: "And how many end up booking?" - "Honestly, maybe 25."
> You: "What's a new patient worth to you over a year?" - "About $600."
> You (typing into the pain calculator: 80 leads, 25 booked, 15 more could book with instant replies, $600 each - time cost left at 0 since you did not ask about it yet): "So if even 15 more of those 55 booked, that's about $9,000 a month - roughly $108,000 a year - walking away. Does that sound fair?"
> Dr. Lee: "...I hadn't thought about it like that."
> You: "If nothing changes for the next 12 months, what happens?" - "We keep paying for Google Ads and wasting half of it."
> You: "Is fixing this a priority right now?" - "Yes. How does your thing work?"

Now the $1,500 + $300/month is tiny next to $108k a year. Same offer, same price - the only change was the order.

## 6. How YOU would apply it
1. On my last 3 sales calls or DM chats, **at what minute did I first mention my service?** Was it before or after they told me a number?
2. For my current offer, **what are the 3 most likely pains** my target niche has, and what's the one question that uncovers each one?
3. Can I name the **money cost and time cost** of the problem for the last prospect I spoke to? If not, I never quantified it.
4. Does my outreach message pitch features ("AI chatbot built in n8n") or **point at a pain** ("noticed your enquiries take a day to get a reply")?
5. When I got an objection recently, **which discovery question did I skip** that would have prevented it?

**When this is the wrong tool: if the person already knows their pain, has budget, and is asking you to just send a quote (an inbound, ready buyer), don't drag them through 20 minutes of questions - confirm the key numbers in 2-3 questions and move on. And never invent or inflate pain that isn't there: if the numbers show the problem is small, say so and walk away. Using these questions to scare someone into buying something they don't need is exactly the scamming the lesson says sales is NOT.**

## 7. When you want to... sell something without being pushy
Step 1. Don't start by talking about what you sell.
Step 2. Ask the person what's going wrong for them right now. Keep asking "what do you mean?" until it's specific.
Step 3. Ask how long it's been going on.
Step 4. Ask how much time it wastes and how much money it costs. Get real numbers from them.
Step 5. Ask what happens if it's still like this a year from now. Then stay quiet and listen.
Step 6. Check they actually want to fix it now.
Step 7. Only then explain how you'd fix it, using their own words and numbers.
Step 8. If there's no real problem, tell them honestly and leave. That's fine.
