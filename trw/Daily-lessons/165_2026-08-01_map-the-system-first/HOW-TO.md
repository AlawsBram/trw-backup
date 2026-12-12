# HOW-TO - Map a workflow on paper before you build it

Applying **Map The System First** to **the TitanStudy "new tutoring enquiry" automation in your self-hosted n8n (flow.titanstudy.com)**.

## 1. What problem this solves

**Are you facing this?** You open n8n at flow.titanstudy.com to "automate enquiries" from the TitanStudy contact form. Two hours later you have 14 nodes, a Code node you half-understand, and the workflow still sends the same parent two emails, crashes when someone leaves the email blank, or an AI "research" step keeps calling the API over and over. When you try to ask for help in the TRW chat (or ask Claude/ChatGPT to fix it), you can't say where it breaks. You just say "it doesn't work".

That fuzziness is the real bug. This lesson fixes it by making you **draw the whole system first**: every box (a **node** - one step), every arrow (data moving to the next step), every **branch** (an if/else fork) and every **loop** (a step that repeats), with the **input** and **output** of each box written down.

**This IS the fix when:** you're about to build something with 4+ steps, any if/else, any AI step, any loop or retry, or you're stuck and can't explain the problem.
**This is NOT the fix when:** the task is one or two steps (e.g. "form → Google Sheet"), or the workflow is already mapped and the bug is a typo, an expired API key or a wrong credential - then just read the n8n execution log.

## 2. Before you start

- **Paper and a pen.** Seriously. That's the main tool. Costs nothing.
- Optional digital version: **Excalidraw** (free, no account) - https://excalidraw.com or **draw.io** (free) - https://app.diagrams.net
- An AI chat to challenge your map: **Claude** (https://claude.ai) or **ChatGPT** (https://chatgpt.com). The free tier is enough. You can photograph your paper drawing and upload it.
- Your n8n instance at **flow.titanstudy.com** - only for the very last step (building). n8n docs: https://docs.n8n.io
- **No money, no API key, no server** are needed for the mapping itself. The optional starter workflow in `build/n8n/workflow.json` also needs no API key - it uses placeholder nodes you swap for real ones later.

Files in this lesson's `build/` folder you'll use:
- `build/system-map-worksheet.md` - fill-in sheet for every box
- `build/challenge-my-map-prompt.md` - the copy-paste prompt that makes AI attack your map
- `build/titanstudy-enquiry-map.md` - the finished worked example (below)
- `build/n8n/workflow.json` - an importable n8n skeleton built from that map

## 3. Step-by-step

This is an IDEA lesson, so the steps are **thinking passes**. Do them in order. Don't skip to n8n.

1. **Write one sentence for the whole system.** "When ___ happens, I want ___ to come out." Example: "When a parent fills the TitanStudy enquiry form, I want them booked into a trial lesson or put on a follow-up email list."
2. **Draw the start box and the end box(es).** Start = the **trigger** (the thing that kicks it off: a form, a schedule, a new row). Ends = every place the data can finally land (booked, nurture list, human review, ignored).
3. **Fill in the middle boxes.** One box = one job. If a box does two jobs ("clean AND score"), split it.
4. **Under every box, write INPUT and OUTPUT.** Name the actual fields: `name, email, subject, year_group, message`. If you can't write the output in one sentence, you don't understand that step yet - stop and think.
5. **Hunt for holes - the "what if" pass.** For each field: what if it's missing? What if it's wrong format? What if this person already exists? Where does each new field (like `score`) actually get *made*? Every answer is a new **conditional node** (IF/Switch).
6. **Draw both sides of every branch.** Every IF has a YES arrow and a NO arrow that go somewhere real.
7. **Find the loops and give each one an exit.** Anything that "tries again" needs a stop rule: (a) found what it needed, (b) **confidence** (how sure the AI/check is) above a level, or (c) **max attempts** (e.g. 3). Write the stop rule on the arrow.
8. **Photograph it and ask AI to challenge it.** Paste the prompt from `build/challenge-my-map-prompt.md`. Ask for missing conditions, steps to cut, and better loop controls - NOT for a whole new design.
9. **Update the map (v2).** Accept the good points, reject anything that adds complexity without a reason.
10. **Only now build in n8n**, one box at a time, in the same order as the drawing. Test each node with the "Execute step" button before adding the next one.

## 4. Testing

Ask yourself these checks. If any answer is "no", the map isn't finished:

- **Can I explain the whole thing to a friend in 60 seconds using only the drawing?**
- **Does every box have a written input and output?**
- **Does every IF have two arrows going somewhere?**
- **Does every loop have a written exit rule with a number in it?**
- **Is every field "born" somewhere?** (Point at the box that creates `score`. If you can't, it's a hole.)
- **Did I run 3 fake test cases through the drawing with my finger?** Use: (1) a perfect enquiry, (2) one with no email, (3) a parent who already enquired last week. Each must end in a real end box.

For the n8n build: send those same 3 test cases to the webhook. Good output = each one ends in a different, correct end node in the execution view, and no node runs more than 3 times in the research loop.

## 5. How this exact example was applied

**Project:** the TitanStudy enquiry form → n8n workflow at flow.titanstudy.com.

**BEFORE (no map):** the "plan" was a single prompt to an AI: *"Build me an n8n workflow that handles tutoring enquiries from my website and books trials."* The AI guessed. Result: Webhook → OpenAI node → Gmail node. No check for a missing email, no duplicate check, the AI decided "qualified" differently each time, and parents who mistyped their email were silently lost.

**AFTER (mapped first):** (full version in `build/titanstudy-enquiry-map.md`)

```
[Webhook: TitanStudy enquiry form]
   IN: raw form POST   OUT: name, email, phone, subject, year_group, message
        │
[Code: Clean & validate]
   IN: raw fields  OUT: trimmed/lowercased fields + missing_fields[] list
        │
[IF: email present & valid?] ──NO──► [Research/ask loop] (see below)
        │YES
[Lookup: already in students sheet / DB?] ──YES──► [Update existing record + tell tutor] (END)
        │NO
[Code: Score lead 0-100]
   IN: subject, year_group, message, phone?   OUT: score + reason
   (score rules written down: exam year +30, subject we teach +30, phone given +20, urgent words +20)
        │
[IF: score ≥ 60?] ──YES──► [Send Cal.com trial link + Telegram alert to tutor] (END: sales)
        │NO
[Add to nurture email list: weekly study tips] (END: nurture)

Research/ask loop:
[Code: attempt = attempt + 1] → [Try to fill gap (e.g. ask parent by SMS / check phone)]
   → [IF: info found OR attempt ≥ 3?]
        found        → back to "Lookup"
        attempt ≥ 3  → [Human review list] (END)
        else         → back to top of loop
```

What the map exposed that the "just prompt AI" version missed:
1. **Where does the score come from?** - nobody had decided. Now it's written rules in one Code node, not an AI mood.
2. **Missing email** - now a real branch instead of a crash.
3. **Duplicate parents** - now updates the existing record instead of double-emailing.
4. **The loop exit** - max 3 attempts, then a human looks at it. No infinite API spend.

Then the map was pasted into Claude with `challenge-my-map-prompt.md`. Useful pushback it gave: "Check duplicates on email AND phone, not just email", and "You don't need a separate 'format name' node - fold it into Clean & validate." Both accepted. The result was built as `build/n8n/workflow.json` (Webhook, Code, IF, NoOp placeholder nodes for Cal.com / Telegram / Sheets so it imports with no credentials).

## 6. How YOU would apply it

Ask yourself:
1. **Which of my workflows or bots would I struggle to explain to someone else right now?** That's the one to map first (TitanStudy quiz grading? the Polymarket bot's entry logic? a client lead-gen flow?).
2. **For each step, can I name the exact fields going in and out - or am I just writing "the data"?**
3. **Where does each important value (score, price signal, quiz grade) actually get created?**
4. **What happens on the bad day:** missing field, duplicate, API down, AI returns rubbish?
5. **Which steps repeat, and what number makes them stop?**

**When this is the wrong tool: don't map tiny one- or two-step automations (form → sheet) - just build them. Don't redraw a system that's already mapped when the bug is clearly a credential, typo or expired key - read the n8n execution log instead. And don't let the drawing become procrastination: if you've redrawn the same map three times without building, build v1 and learn from what breaks.**

## 7. When you want to... plan a computer task properly before you make it

1. **Get a piece of paper.**
2. **Write what starts it** (for example "a parent fills in the form") in a box on the left.
3. **Write where it should finish** in boxes on the right (for example "trial lesson booked", "added to email list").
4. **Fill in the steps in between,** one small job per box, with arrows joining them.
5. **Under every box, write what goes in and what comes out.**
6. **Ask "what if?" at every box:** what if something's missing, wrong, or already there? Draw a fork for each answer.
7. **If any step repeats, write when it must stop** - for example "after 3 tries, give it to a human".
8. **Show your drawing to an AI** and ask it: "What did I forget? What can I remove? Where could this get stuck?"
9. **Fix your drawing, then build it** one box at a time, testing each box as you go.
