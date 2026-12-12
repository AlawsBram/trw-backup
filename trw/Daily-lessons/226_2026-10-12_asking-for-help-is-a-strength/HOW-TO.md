# HOW-TO - Get unstuck fast by asking one good question

Applying "Asking for Help Is a Strength" to your self-hosted n8n automations at flow.titanstudy.com.

## 1. What problem this solves
**Are you facing this?** You've been staring at an n8n workflow on flow.titanstudy.com for two evenings. Maybe the HTTP Request node keeps returning a red `400 Bad Request`, or an expression like `{{ $json.score }}` comes out empty, or the Schedule Trigger just doesn't fire. You keep clicking "Execute workflow", changing random settings and hoping. You haven't asked anyone because it feels like you *should* be able to work it out, or because the question feels dumb. Meanwhile the TitanStudy automation you wanted live this week isn't live, and you're starting to not want to open n8n at all.

**This is the fix when:** you've genuinely tried (read the error, checked the node's input/output, searched once or twice) and you're still going in circles.

**This is NOT the fix when:** you haven't looked at the error message yet, or the answer is on the first page of the n8n docs. Do your part first. It's also not the fix for things only you can decide, like which feature TitanStudy should build next. Advice can help there, but nobody can make that call for you.

## 2. Before you start
All free. No money, no API key, no new server.
- **Your TRW AI-Automation campus account**, for the expert support channels and captains (where the lesson tells you to ask). Link: https://www.jointherealworld.com (log in to the app).
- **n8n Community Forum** (free account), for n8n-specific bugs: https://community.n8n.io
- **n8n Docs**, for the "do your part first" step: https://docs.n8n.io
- **The help-request template and builder** in this lesson's `build/` folder:
  - `build/ask-for-help-template.md` (copy-paste template + checklist)
  - `build/help-request-builder.html` (open it in any browser, fill the boxes, copy the finished question; works offline)
- A timer (your phone is fine).

## 3. Step-by-step
1. **Start a stuck timer.** When something breaks, set a timer for 45 minutes. This is your "do your part first" window. (The 45 minutes is my suggestion; the lesson doesn't give a number.)
2. **Read the actual error.** In n8n, click the failed node (red border) and read the full error text, not just the title. Copy it somewhere.
3. **Check the data going in and coming out.** Open the node and look at the INPUT panel (left) and OUTPUT panel (right). Is the field you're using actually there? Is it spelled the same?
4. **Do one round of research.** Search the exact error text in the n8n docs and the n8n forum. Try at most 2 or 3 things you find. Write down what you tried and what happened each time.
5. **When the timer ends and you're still stuck, stop and ask.** Don't keep looping. Looping is where days and motivation disappear.
6. **Write the question with the template** (`build/ask-for-help-template.md`, or fill in the HTML builder). It has five parts:
   - **Goal**: what you're trying to make happen, in one sentence.
   - **Setup**: n8n version and self-hosted or cloud, plus the nodes involved, in order.
   - **What I tried**: the 2 or 3 things from step 4.
   - **What happened**: the exact error, copied, plus a screenshot.
   - **What I expected**: what "working" would look like.
   - Then **one specific question** at the end.
7. **Remove secrets** before posting. Blur API keys, passwords and student emails in screenshots. Never paste credentials.
8. **Post it in the right place**: the campus expert support channel for automation/n8n help, or the n8n forum for a pure n8n bug.
9. **Engage with whoever replies.** Answer their follow-up questions quickly, try their suggestion, and report back with "that worked" or "tried it, now I get X". Also reply to any captain who has messaged you.
10. **Close the loop and give back.** Once it's fixed, post the fix in the thread. Then answer one other person's question this week that you now know the answer to.

## 4. Testing
Ask yourself these questions:
- **"Could a stranger answer my question without asking me anything back?"** If they'd have to ask "which node?", "what error?" or "what did you try?", your question isn't finished yet.
- **"Did I do my part first?"** Can you list at least 2 things you tried? If not, you asked too early.
- **"Did I ask before I lost a whole day?"** If you've been stuck for more than one session with no question posted, you waited too long.
- **"Did I reply to everyone who tried to help?"** Zero unanswered replies or captain DMs.

It worked if you got unstuck in hours instead of days, *and* the thread shows a clear question, your replies and the final fix.

## 5. How this exact example was applied
**The real situation (worked example):** a TitanStudy workflow on flow.titanstudy.com that takes a finished quiz, asks an AI tutor for feedback, and saves the result.

Nodes, in order:
`Webhook` (receives quiz result from titanstudy.com) → `Set` (keeps `student_id`, `quiz_id`, `score`, `wrong_answers`) → `HTTP Request` (POST to the AI model API with the tutor prompt) → `Google Sheets` (Append row) → `Respond to Webhook`.

The `HTTP Request` node fails with:
`400 - Bad Request: "messages: field required"`

**BEFORE (the question the lesson warns about, after two silent evenings):**
> my n8n isnt working, the AI node keeps erroring?? anyone know why

Nobody can answer this. A helper has to ask five questions first, the student goes quiet, and the thread dies.

**AFTER (after a 45-minute "do your part" window and the template):**
> **Goal:** When a student finishes a quiz on TitanStudy, send their wrong answers to the AI tutor and save its feedback to Google Sheets.
> **Setup:** n8n self-hosted (Docker), v1.x. Webhook → Set → HTTP Request (POST to the AI API) → Google Sheets Append → Respond to Webhook.
> **What I tried:**
> 1. Checked the Set node output. `wrong_answers` is there as an array.
> 2. Searched the error on community.n8n.io. Found a post saying the body must be JSON, so I switched "Body Content Type" to JSON. Same error.
> 3. Pasted the body into a JSON validator. It's valid.
> **What happened:** `400 - Bad Request: "messages: field required"` (screenshot attached, API key blurred).
> **What I expected:** a 200 response with the tutor's feedback text.
> **My question:** I'm using "Using Fields Below" with a field called `messages` whose value is `{{ $json.wrong_answers }}`. Is that the wrong way to send a nested array, and should I use "Using JSON" instead?

**What happened next:** an expert replied within the hour: "Yes. 'Using Fields Below' sends `messages` as a string, not an array. Switch to *Specify Body → Using JSON* and build the full object." The student replied, tried it, and posted "fixed, thanks, here's the working body". The workflow went live that night instead of after another lost weekend. Writing the question also brought them about 80% of the way to the answer on their own. That happens often.

## 6. How YOU would apply it
1. What have I been stuck on for more than one session without telling anyone, in n8n, TitanStudy, my bots or client outreach?
2. If I posted my current problem right now, would it have Goal / Setup / Tried / Happened / Expected, or would it just say "help, it's broken"?
3. Which captain DMs or replies to my questions have I left unanswered? Can I reply to all of them today?
4. Where am I pretending to understand something (a quiz answer, an n8n concept, a sales call) because asking feels embarrassing?
5. What's one question in the campus chat this week that I could answer for someone else?

**When this is the wrong tool: when you haven't tried anything yet (read the error and do 30 to 45 minutes of your own digging first), when the answer is a quick docs search away, when the question would mean pasting secrets (API keys, student data, trading-bot keys or strategy) into a public channel, or when the decision is yours to make (what to build, which client to chase). Asking can inform that choice, but nobody else can make it for you.**

## 7. When you want to... stop being stuck for days on something you're building
Steps:
1. When something breaks, give yourself about 45 minutes to try to fix it alone.
2. In that time, read the error message carefully, look at what's going in and out, and search the exact error online.
3. Write down each thing you tried and what happened.
4. If you're still stuck when time is up, stop trying random things.
5. Write a short message: what you want to happen, how it's set up, what you tried, what actually happened, what you expected, and one clear question.
6. Hide any passwords or private info, then post it where the experts are (the campus help channel or the n8n forum).
7. When someone answers, reply quickly, try their idea, and tell them whether it worked.
8. When it's fixed, post the fix, and help someone else with a question you can now answer.
