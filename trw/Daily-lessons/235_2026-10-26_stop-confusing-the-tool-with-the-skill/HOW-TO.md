# HOW-TO - Rewrite your agency pitch around problems, not tools
Applying *Stop Confusing the Tool With the Skill* to your AI-Automation agency's client outreach (cold DMs, emails and the offer you sell to businesses).

## 1. What problem this solves
**Are you facing this?** You send cold messages like "I build AI chatbots and n8n automations, want one?" and get no replies, or "how much?" and then silence. Your portfolio is a list of tools you know. Every time a new AI builder drops on X, you feel behind and wonder whether your skills just expired. Prospects compare you to a $20/month app because you've *presented* yourself as someone who runs an app.

This lesson fixes **how you position yourself and what you practise**. You stop selling "I know tool X" and start selling "I find and fix this kind of business problem". The tool becomes a detail you choose later.

**It is the fix when** your offer, bio or outreach is led by tool names, or when you feel threatened by every new tool release.
**It is not the fix when** you really can't build anything yet. Then you do need hands-on tool practice first. Thinking about problems doesn't replace being able to deliver. It is also not the fix when your problem is volume (you've sent 10 messages total). Send more first.

## 2. Before you start
- **Your current outreach material**: your last 10 cold messages or emails, your agency bio (X/Instagram/LinkedIn) and any offer page. Copy them into one document.
- **A free notes doc**: Google Docs (https://docs.google.com) or Notion (https://www.notion.so).
- **Optional: a free AI chat** to help rewrite: Claude (https://claude.ai) or ChatGPT (https://chatgpt.com). The prompt is in `build/problem-first-rewrite-prompt.md`.
- **The checklist** in `build/tool-vs-skill-audit.md`.

**No money, no API key and no server needed.** It's a thinking exercise plus rewriting text. It takes about 45 minutes.

## 3. Step-by-step
1. **Highlight every tool name.** Go through your bio, offer and last 10 messages. Highlight every mention of n8n, Make, Lovable, Claude, GPT, Voiceflow, "AI agent", "chatbot" and so on. Count them. This is your "tool-first score".
2. **For each highlight, ask "what problem does this solve for *them*?"** Write the answer in the business owner's words, not yours. "n8n automation" becomes "new website enquiries get a reply in 60 seconds instead of next morning".
3. **Attach a cost to the problem.** Business owners buy to escape pain. Estimate it: "a dental clinic that misses 15 calls a week at roughly £150 per new patient loses about £2,000 a week". Rough is fine. Showing you *thought about their business* is the skill.
4. **Rewrite the offer as one sentence:** "I help **[type of business]** stop **[specific problem]** so they **[result they care about]**." No tool names allowed.
5. **Rewrite the outreach messages** with the same rule: open with *their* situation, name the problem, hint at the result, and ask one easy question. Tools only appear if they ask "how does it work?"
6. **Write a "tool-swap" note for each service you sell.** Write two different ways you could build it (for example n8n, or Make, or a Python script, or a plain AI-assistant setup). If you can only think of one way, that's a gap. Go and learn the *problem*, not a second tool.
7. **Rebalance your learning week.** For every hour of tool tutorial, spend at least 30 minutes on the business side: read a niche's reviews on Google Maps, watch how their booking works, ask an owner what annoys them most. That builds the skill that doesn't expire.

## 4. Testing
Ask yourself these and answer honestly:
- **"If n8n, Claude and Lovable all shut down tomorrow, would my offer sentence still be true?"** If yes, you did it right. If the offer dies with the tool, go back to step 4.
- **The 10-second test:** show your new message to someone who knows nothing about AI (a parent, a friend). Can they say what problem you solve? If they say "something with AI bots", rewrite it.
- **Count tool names** in the rewritten material. The target is **zero** in the opening message.
- **The real-world signal:** over the next 20 to 30 messages, track the reply rate and how many replies are about *their problem* ("yeah, we do miss calls") rather than price. More problem-talk means the rewrite is working.

## 5. How this exact example was applied
**Project:** your AI-Automation agency outreach, aimed at local service businesses (for example driving schools or tutoring centres). You already understand that market from running TitanStudy.

**Before (tool-first cold DM):**
> "Hey! I'm an AI automation specialist. I build custom n8n workflows and GPT-powered chatbots with Claude and Lovable. I can automate your business with AI agents. Want a demo? 🚀"

Tool-first score: **6 tool or buzzword mentions, 0 problems, 0 results.** The owner can't tell what it does for them and files it as spam.

**The thinking passes:**
- Pass 1 (business): tutoring centres get most enquiries in the evening, from parents on their phones, after staff have gone home.
- Pass 2 (problem): an enquiry answered the next morning has often already booked with a competitor.
- Pass 3 (cost): 10 late enquiries a week × 30% lost × about £400 a term per student is roughly **£1,200 a term** walking away.
- Pass 4 (solution, tool chosen *last*): an instant reply that answers common questions and books a free trial lesson. *Behind the scenes* you'd build it in your self-hosted n8n at flow.titanstudy.com: a **Webhook** node (catches the form) → an **AI Agent / OpenAI Chat Model** node (writes a personal reply) → a **Gmail** or **Twilio** node (sends it) → a **Google Calendar** node (offers trial slots). The client never needs to hear those names.

**After (problem-first cold DM):**
> "Hi Sarah, I noticed most parents ask about lessons in the evening, after your office closes. If they wait till morning, plenty have already booked somewhere else. I set up instant replies that answer their questions and book a free trial lesson, even at 10pm. Roughly how many enquiries do you think come in after hours each week?"

Tool-first score: **0.** It names her situation, the problem, the cost (implied), the result, and asks one easy question that gets her talking about *her* numbers.

**Offer sentence, before:** "AI automation & n8n workflow agency."
**Offer sentence, after:** "I help tutoring centres and driving schools stop losing evening enquiries, so more parents book a trial lesson the same night."

**Tool-swap note:** the same solution could run on n8n, Make.com, a Python script, or a hosted AI receptionist. So the skill being sold is "fix the after-hours enquiry leak", and the tool can change without the offer changing.

## 6. How YOU would apply it
- If a client asked "why should I pay you instead of a $30 app?", what would I answer *without* mentioning a tool?
- Which of my services would still make sense if my favourite tool disappeared this week?
- How many hours this week went on tutorials, and how many on understanding a real business's numbers and customers?
- Can I describe each project I've built (TitanStudy's AI tutor, my n8n flows, my trading bots) by the **problem it solved and the result**, before I mention the stack?
- When I copy a template or prompt, can I explain in one sentence *why* it fits this specific client?

**When this is the wrong tool: if you can't actually deliver yet, if you're talking to a technical buyer (a developer or CTO who needs to know the stack for security, hosting or maintenance reasons), or if a job specifically asks for one tool (like "n8n developer needed on Upwork"), then naming the tool is correct and expected. Also don't swing so far that you ignore tools. You still need to be good with them. The lesson is about where your value and identity sit, not about refusing to learn software.**

## 7. When you want to... sell what you fix, not what you use (the plain-English version)
1. **Step 1:** Look at how you describe yourself to customers. Circle every app or tech word.
2. **Step 2:** For each circled word, ask "what annoying problem does this get rid of for the customer?" Write that down in plain words.
3. **Step 3:** Guess roughly how much that problem costs them in money or time each week.
4. **Step 4:** Write one sentence: "I help [these people] stop [this problem] so they get [this good thing]." No app names.
5. **Step 5:** Rewrite your messages to customers so they start with *their* problem and end with a simple question about it.
6. **Step 6:** For every thing you sell, think of a second way you could build it. If you can't, learn more about the problem, not just another app.
7. **Step 7:** Each week, spend some of your learning time on how businesses actually work, not only on how apps work. Apps change every month. Knowing how to fix problems lasts.
