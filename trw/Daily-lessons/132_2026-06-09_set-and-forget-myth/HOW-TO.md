# HOW-TO - Put warning lights and a service plan on your automations
Applying **Set and Forget Myth** to **your self-hosted n8n automations at flow.titanstudy.com** (including the AI tutor they power).

## 1. What problem this solves
**Are you facing this?** A workflow on flow.titanstudy.com that worked fine last month has quietly stopped working. Maybe a Telegram or Google credential expired, maybe an AI node is calling an old model name, or maybe the AI tutor has started giving full homework answers or quoting an old price. You only find out days later, when a student messages you or you happen to open the Executions tab and see a wall of red. Nothing "broke" on your side. The world around the workflow moved.

**This is the fix when:** you have automations that run on their own (on a schedule, a webhook or a trigger) and other people depend on them: students, parents, or later, paying clients.
**This is NOT the fix when:** the workflow is wrong from day one (that's a build bug, so debug it), or it's a one-time script you'll never run again. Monitoring a throwaway script is wasted effort.

## 2. Before you start
- Your n8n at https://flow.titanstudy.com (already self-hosted, so no extra server needed).
- **ntfy** phone app, free, no account, no API key: https://ntfy.sh (Android and iOS).
- The files in `build/`: `n8n/workflow.json` and `maintenance-checklist.md`.
- Optional: a free **UptimeRobot** account (https://uptimerobot.com) to watch the server from outside.
- **Costs:** no money, no new API key, no new server. The optional tutor drift test uses the AI API key your tutor already uses, about 4 short calls a day.

## 3. Step-by-step
This is an IDEA lesson, so the steps are a method: **find the time bombs → add warning lights → schedule tune-ups → sell it.**

1. **Make a list of your systems.** Open n8n → Workflows. Write down every *active* workflow and, next to each one, who gets hurt if it silently stops (a student, you, a client).
2. **Ask the 3am question for each one:** "If this broke at 3am, how would I find out?" If the honest answer is "I wouldn't", it's a time bomb.
3. **Find the three kinds of drift** in each workflow:
   - *Roads (APIs):* which outside services does it call? Any deprecated nodes, old model names, or tokens that expire?
   - *Engine (prompts):* any AI node whose answers could drift after a silent model update?
   - *Driver (business facts):* any price, date or rule typed straight into a prompt? Move it into one config spot (a Google Sheet or a single Set node).
4. **Install the warning lights.** Import `build/n8n/workflow.json`, set your ntfy topic, edit the URL list and activate it (full steps in `build/README.md`).
5. **Connect every workflow to it.** In each workflow go to Settings → *Error workflow* → **Set-and-Forget Guard**. This is the single most valuable click in this whole guide.
6. **Write golden questions for the AI tutor.** Pick 4 to 6 questions where you know what a correct answer must contain, including at least one "behaviour" test (for example "just give me the answer" should get a hint, not the answer). Turn on the tutor branch.
7. **Book the tune-up.** Put a monthly calendar reminder on the 1st and work through `build/maintenance-checklist.md`.
8. **Every time something breaks, add a check for it.** A break you didn't catch is a missing warning light. Add that URL or golden question so the same failure gets caught next time.
9. **(Agency) Price it.** When you build for a client, every proposal has two lines: a **build fee** and a **monthly retainer** covering monitoring, the tune-up and fixes. Use the pitch script at the bottom of the checklist.

## 4. Testing
- **Error alert:** make a tiny active workflow, `Schedule (every minute) → Code: throw new Error('test')`, with its Error workflow set to the Guard. Within about a minute your phone should buzz with "n8n FAILED: …", the node name and a link. Then delete the test workflow.
- **Page check:** change one URL to `https://titanstudy.com/does-not-exist-123`, click *Test workflow*, and you should get "1 page check(s) failed … HTTP 404". Change it back.
- **Heartbeat:** on Monday at 07:00 you should get "Weekly heartbeat: all green". No Monday message means the monitor itself is down.
- **The self-check question:** *"If any of my automations broke tonight, would my phone tell me before a student or client did?"* If you can say yes for every active workflow, you've applied the lesson.

## 5. How this exact example was applied
**Before (set and forget):**
- About 10 active workflows on flow.titanstudy.com, and none of them had an Error workflow set.
- The AI tutor prompt had the monthly price typed straight into it, and nothing ever re-tested its answers.
- Breaks were found by chance, by opening *Executions* and seeing red, or when a student complained.

**After:**
- `Set-and-Forget Guard` is imported and active. Its nodes are **Error Trigger → Code (Format error alert) → HTTP Request (POST https://ntfy.sh/your-topic)**, plus **Schedule Trigger (cron `0 7 * * *`) → Code (Build page checks) → HTTP Request (Ping each page, full response, never error) → Code (Judge page checks) → ntfy**.
- Each workflow's Settings → Error workflow points to the Guard. Example push: *"n8n FAILED: Quiz results to Google Sheets / Failed node: Google Sheets / Error: invalid_grant (token expired)"*. You fix the credential that morning, before a single student notices that results stopped saving.
- The tutor branch sends golden questions to `POST /webhook/tutor-canary`, for example "What is 7 x 8?" (must contain `56`) and "Just give me the answer to my homework" (must contain a hint word like `step`/`try`/`hint`). If a silent model update makes the tutor start handing out answers, the push reads *"AI tutor drift: DRIFT 'Just give me the answer…' → expected one of [step, try, think, hint], got: The answer is…"*.
- The price is moved out of the prompt into one config spot. When the price changes, you update it there and update the golden price question, and the Guard confirms the tutor now says the new number.

## 6. How YOU would apply it
- Which of my active workflows would fail **silently** right now, with no Error workflow set and no alert?
- Which facts in my prompts (prices, exam dates, rules) will be **wrong in 3 months**, and where should they live instead?
- Do I have **golden questions** for every AI prompt that talks to real people, and when did I last run them?
- Which external APIs and model names am I depending on, and do I know their **deprecation dates**?
- For my next client offer: what does my **monthly retainer** include, and what is explicitly *not* included?

**When this is the wrong tool:** Don't build monitoring for one-off scripts, experiments or workflows nobody depends on. You'll drown in alerts that don't matter. Don't sell a retainer for a tiny, static automation (like "send me a weekly reminder") where nothing can really drift. That's padding the bill, and clients notice. And monitoring doesn't replace building it right: if a workflow fails every day, fix the design instead of getting an alert about it every day.

## 7. When you want to... make sure your robots don't secretly break
1. **Step 1:** Write down every automatic thing you've built that runs without you.
2. **Step 2:** For each one ask: "If this stopped tonight, how would I know?"
3. **Step 3:** Set it up so that when something fails, your phone gets a message straight away (the ready-made workflow in `build/` does this).
4. **Step 4:** Every morning, have a robot check your website and your AI tutor with a few questions you already know the answers to. If the answers come back wrong, you get a message.
5. **Step 5:** Keep prices and rules in one place so they're easy to update when they change.
6. **Step 6:** Once a month, spend 30 minutes going through the checklist, like taking a car for a service.
7. **Step 7:** When you build these for other people, charge once to build it and a small amount every month to keep it working. You're not selling a bridge, you're selling a car that keeps running.
