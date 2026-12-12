# HOW-TO - Map the process before you touch the tool

Applying *Get Your Head Out of the Dirt* to your self-hosted n8n automations at flow.titanstudy.com (specifically the TitanStudy tutoring-enquiry lead flow).

## 1. What problem this solves
**Are you facing this?** You open n8n at flow.titanstudy.com, drag in a Webhook node, then an OpenAI node, then a Gmail node... and an hour later you have a workflow that "runs" but you can't say what business problem it fixes. Or a parent fills in the "book a tutor" form on titanstudy.com and you're not sure if anyone ever replied. Or n8n changes a node, an API starts rate-limiting (refusing too many requests), or a price goes up - and the whole thing feels fragile because the only place the process exists is *inside the tool*.

**This is the fix when:** you're about to build or rebuild an automation, you're scoping work for a client, or a workflow keeps breaking and you don't know why.

**This is NOT the fix when:** the process is already clear and written down and you just have a technical bug (a wrong credential, a broken expression). Then go debug the node - you don't need a thinking exercise.

## 2. Before you start
- **Pen and paper**, or any notes app. Seriously - the first pass must be tool-free.
- **The worksheet in this lesson:** `build/process-first-worksheet.md` (copy it per project).
- Optional, for drawing the flow: **Excalidraw** - https://excalidraw.com (free, no account).
- Later, to build: your n8n at https://flow.titanstudy.com (already self-hosted). n8n docs: https://docs.n8n.io

**Costs:** no money, no API key, no server needed for the method itself. You only touch n8n in the last step.

## 3. Step-by-step
1. **Pick one flow.** One, not "the whole website". Example: "a parent enquires about tutoring".
2. **Write the problem in one sentence with zero tool names.** "Parents ask about tutoring and some never hear back." If you can't do this, stop - you don't know the problem yet.
3. **Ask the four questions from the lesson**, and write an answer to each:
   - What is actually happening here today?
   - Where is **time** lost?
   - Where are **leads** lost?
   - Where is **follow-up** missing?
4. **Draw the process as a chain of plain verbs.** Use the lesson's template: *comes in -> is seen -> gets a fast reply -> is tracked -> is followed up -> outcome (won/lost)*. One box per step, no logos.
5. **Mark the leaks.** Put a red X on every box where things currently fall through the cracks. Next to it, write what it costs (e.g. "about 1 in 4 enquiries never answered").
6. **Set a result target for each leak, in client language.** "Every enquiry gets a reply within 5 minutes." "No lead goes 48 hours without a follow-up." These are what you'd actually sell or measure.
7. **Only now, choose tools.** For each box, list *two* ways it could be built (e.g. n8n Webhook node OR a Tally/Google Form trigger; Google Sheets OR Airtable for tracking). Pick based on cost, what already exists, and who maintains it - not on what you like.
8. **Build in n8n**, one node group per process box, and name each node after the process step ("2 - Seen: alert Telegram"), not after the tool.
9. **Run the swap test:** for your chosen tools, write one line each: "If this died tomorrow, I'd replace it with ___." If you can fill every line, your process is portable.

## 4. Testing
Ask yourself these, and you must answer "yes" to all:
- Could I explain this whole workflow to someone **without saying a single tool name**?
- Does every node in n8n map to a **box on my paper process** (and vice versa)?
- Is there a **measurable result** for each leak (minutes to reply, % followed up)?
- Did I write down an **alternative tool** for every step?

For the built workflow: send a fake enquiry through the form. Good output = you see an alert within seconds, the parent gets an acknowledgement email, a row appears in the tracking sheet with status "New", and 48 hours later, if status is still "New", a follow-up fires. If any step is silent, that's a leak you haven't plugged.

## 5. How this exact example was applied
**Project:** the TitanStudy "Book a tutor" enquiry, handled by n8n at flow.titanstudy.com.

**Before (tool-first):** a single workflow: `Webhook` -> `OpenAI` ("write a friendly reply") -> `Gmail: Send`. It looked smart, but:
- Nobody at TitanStudy was *notified* - the AI replied, the human never saw the lead (leak at "seen").
- Nothing was *recorded* - no way to know who enquired last week (leak at "tracked").
- If the parent didn't answer, nothing happened again (leak at "followed up").
- When OpenAI returned a rate-limit error, the whole flow failed and the parent got **nothing** (fragile because it depended on one tool for the core step).

**Process map written first (no tools):**
1. Enquiry comes in (name, email, subject, year group).
2. Team sees it within 1 minute.
3. Parent gets a reply within 5 minutes.
4. Enquiry is logged with a status (New / Replied / Booked / Lost).
5. If still "New" or "Replied" after 48h, a follow-up goes out; after a second silence, mark Lost.

**After (process-first n8n build):**
- `Webhook` node "1 - Comes in" (POST from the titanstudy.com form).
- `Google Sheets: Append Row` "4 - Tracked" with status = New and timestamp.
- `Telegram: Send Message` "2 - Seen" to the TitanStudy chat with the parent's details.
- `OpenAI` (Message a Model) "3 - Draft reply", with **"Continue On Fail"** turned on, and an `IF` node after it: if the AI failed, a `Set` node supplies a fixed template reply instead. The parent is answered either way.
- `Gmail: Send` "3 - Reply", then `Google Sheets: Update Row` status = Replied.
- A second workflow: `Schedule Trigger` (every hour) -> `Google Sheets: Get Rows` where status is New/Replied and older than 48h -> `Gmail: Send` follow-up -> update status / mark Lost after second attempt.

**Swap test written down:** Google Sheets -> could be Airtable or Supabase. Telegram -> could be email or Slack. OpenAI -> could be Claude or a fixed template (already the fallback). n8n itself -> the same five boxes could be rebuilt in Make. The process lives on paper, so no single tool can kill it.

## 6. How YOU would apply it
- Can I describe what my last n8n workflow *does for a person* in one sentence without naming n8n, OpenAI or any node?
- In my TitanStudy flows (enquiries, quiz sign-ups, AI-tutor feedback), which step is the leak - unseen, slow reply, untracked, or no follow-up?
- If OpenAI doubled its price tomorrow, which of my workflows break completely, and what's my written fallback?
- When I pitch a client, am I selling "an AI agent" or "no lead waits more than 5 minutes"?
- Am I picking n8n because it fits this job - or just because it's the tool I know?

**When this is the wrong tool:** when you're deliberately *learning* a tool (a sandbox build to master n8n is fine - that's practice, not client work), when the process is already documented and you just need to fix a broken node or credential, or for a 3-step personal automation where mapping takes longer than building. Don't turn a five-minute fix into a whiteboard session.

## 7. When you want to... make sure your automation actually fixes the real problem
Step 1. Before opening any app, write one sentence: what goes wrong for the person today?
Step 2. Write the steps the job should go through, like a recipe: it arrives, someone sees it, someone answers fast, it's written down, someone checks back later.
Step 3. Circle the steps where things get forgotten or are slow. Those are the leaks.
Step 4. For each leak, write the result you want, like "answered in 5 minutes".
Step 5. Only now pick the apps to do each step. Write a backup app next to each one.
Step 6. Build it, naming each piece after the recipe step it does.
Step 7. Test with a fake customer and check every recipe step really happened.
