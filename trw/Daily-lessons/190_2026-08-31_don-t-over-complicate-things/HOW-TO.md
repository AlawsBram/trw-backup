# HOW-TO - Strip a client demo down to the simplest version that gets a "yes"
Applying "Don't Over Complicate Things" to your AI-Automation agency work: building demo prototypes for prospects on your self-hosted n8n (flow.titanstudy.com).

## 1. What problem this solves
**Are you facing this?** You found a prospect (a business you'd like as a client) - say a local driving school or dentist - and you've been "getting the demo ready" for days. It now has a lead-scoring agent, a CRM sync, a Google Sheets dashboard, WhatsApp, email *and* SMS. You still haven't shown it to anyone, it breaks in three places, and every time you open it you add something else. Meanwhile your outreach messages are long paragraphs explaining all of this, and the replies are... nothing.

This lesson is the fix when:
- you are **before the sale** (getting attention, booking a call, getting a "yes"), or
- you are delivering and the client's actual problem is small, but your build is big.

It is **not** the fix when:
- a paying client has already told you, clearly, that they need the bigger thing (for example "we get 400 enquiries a day, it must log to our CRM") - then the complexity is *demanded by reality* and you should build it properly;
- "simple" would mean unsafe - e.g. skipping error handling on a workflow that touches money, real customer data, or your trading bots.

## 2. Before you start
- **Your n8n instance** at https://flow.titanstudy.com (already self-hosted, so no extra cost). n8n docs: https://docs.n8n.io
- **A free screen recorder** to show the demo without a live call: Loom free plan https://www.loom.com or OBS https://obsproject.com
- **One sheet of paper or a note** (Google Docs https://docs.google.com is fine) for the "complexity gate" in `build/complexity-gate.md`.
- **Money / keys / servers:** the *method* needs **no money, no API key and no new server**. The example demo below uses one AI step, which needs an **OpenAI API key** (https://platform.openai.com/api-keys, pay-as-you-go, a demo costs cents). If you want zero cost, swap that node for a fixed template reply - the demo still works for showing the idea.

## 3. Step-by-step
This is an IDEA lesson, so the steps are thinking passes you run on any demo, offer or outreach message.

1. **Name the stage you are at.** Pick one: *get attention* -> *get a reply* -> *book a call* -> *get a yes* -> *deliver* -> *expand*. Write it at the top of your note.
2. **Write the "next stage" in one sentence.** Example: "The owner replies 'can you set this up for us?'". That sentence is your only goal.
3. **List everything you've built or planned.** Every node, feature, integration, paragraph of the message.
4. **Run the "who asked?" test on each item.** Next to each one write the *real person* who asked for it, or the *real problem* it solves for this prospect. If the answer is "nobody / I thought it would look cool / I just learned how", mark it CUT.
5. **Find the smallest version that still shows the one result.** Usually: one trigger -> one useful action -> one visible output. If you can't show the result in under 60 seconds, it is too big.
6. **Time-box it.** Give the simple version **3 hours max** to build. When the timer ends, it gets shown, finished or not.
7. **Show it to real prospects.** Send a short Loom or a 2-3 line message. Do not explain the tech; show the result.
8. **Write down what they ask for.** Their words ("can it also...", "we'd need it to...") become your *only* allowed list of upgrades. That's "the need creates the tool".
9. **Only then add complexity** - one requested upgrade at a time, and re-run steps 1-4 before each.

## 4. Testing
Ask yourself these after each pass:
- **"Could I show this result in under 60 seconds to someone who's never heard of n8n?"** If no, it is still too complicated.
- **"Can I point to a real person or real problem behind every part?"** Any part without one should be gone.
- **"Did this move me to the next stage?"** Real signals: a reply, a booked call, a "how much?", a "can you do this for us?". Likes, your own pride, and "it looks impressive" don't count.
- **"Could the prospect repeat my offer back to me in one sentence?"**
- Numbers check after a week: if a simple version got even 1 real conversation and the big build got 0, the lesson worked.

## 5. How this exact example was applied
**Prospect:** a local driving school that misses website enquiries in the evening.

**Before (over-complicated, 6 days in, never shown):**
- 9 workflows on flow.titanstudy.com: Webhook -> AI Agent node with a vector store (a database the AI searches through) of the school's FAQ -> lead-scoring AI step -> HubSpot sync -> Google Sheets "dashboard" -> Twilio SMS -> WhatsApp follow-up -> weekly report email -> error workflow.
- Outreach message: 140 words about "AI agents, RAG (an AI looking things up in documents), multi-channel follow-up and an analytics dashboard".
- Result: no demo sent, 0 replies to 15 messages.

**After (built in about 2 hours):** one workflow, 3 nodes:
1. **n8n Form Trigger** (`n8n-nodes-base.formTrigger`) - fields: Name, Email, "What do you want to know?". This stands in for their website contact form.
2. **OpenAI** node (`@n8n/n8n-nodes-langchain.openAi`, "Message a Model") with the prompt:
   > You are the friendly receptionist for {School Name}, a driving school in {Town}. Lessons cost {price} per hour; first lesson is {offer}. Write a short, warm reply (max 80 words) to this enquiry. If you don't know something, say the instructor will call them tomorrow. Enquiry: {{ $json["What do you want to know?"] }}
3. **Gmail** node (`n8n-nodes-base.gmail`, "Send") - sends that reply to the enquirer's email instantly, and BCCs the owner.

Then a 45-second Loom: "Here's someone filling in your form at 10pm, here's the reply landing in their inbox 5 seconds later."

New outreach message (38 words):
> Hi {Name}, I noticed enquiries on your site probably sit until morning. I built a quick version for {School} that answers them instantly at any hour - 45-sec video here: {Loom link}. Worth a 10-min chat?

**What changed:** the demo shows **one result**, the message asks for **one small yes**. When the owner replies "can it also put them in our booking sheet?", *that* is when the Google Sheets node gets added - because a real person asked. HubSpot, SMS and the dashboard stay unbuilt until someone needs them.

## 6. How YOU would apply it
1. Which thing am I building right now that **no prospect or client has seen yet** - and how many hours have I put into it?
2. For each node/feature in my current demo, **who asked for it?**
3. What is the **one result** this prospect would actually pay for, and can I show it in under 60 seconds?
4. Is my outreach message **short enough to read on a phone in 10 seconds**, and does it ask for one small thing?
5. Am I adding this upgrade because **reality demands it** (a client asked, volume grew, the simple version broke) - or because I just learned a cool new n8n trick?

**When this is the wrong tool: don't use "keep it simple" as an excuse once a paying client has clearly asked for the bigger system, when volume or reliability really requires proper structure (error handling, logging, retries), or anywhere a shortcut could lose money or leak data - like your live Polymarket/crypto bots or students' personal data on TitanStudy. Simple means "no unneeded parts", not "skip the parts that keep it safe".**

## 7. When you want to... show a business owner something they'll say yes to, without wasting a week
Step 1. Write down what you want the business owner to do next (for example: "reply and say they're interested").
Step 2. Write down everything you were planning to build or say.
Step 3. Cross out anything the owner didn't ask for and doesn't need to see to understand the idea.
Step 4. Build only the smallest version that shows one useful result. Give yourself 3 hours, no more.
Step 5. Record a short video of it working and send it with a short, friendly message.
Step 6. Listen to what they ask for. Write it down.
Step 7. Only add the things they asked for, one at a time. Nothing extra "just because".
