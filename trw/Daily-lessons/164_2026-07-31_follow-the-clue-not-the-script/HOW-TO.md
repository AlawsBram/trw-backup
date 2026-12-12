# HOW-TO - Turn one won client into a clue-following lead finder

Applying *Follow The Clue Not The Script* to your **AI-Automation agency lead-gen** (client outreach), run from your self-hosted n8n at flow.titanstudy.com.

## 1. What problem this solves
**Are you facing this?** You built an n8n scraper: pick "dental clinics, Manchester, 5-50 staff", pull 300 rows from Google Maps or Apollo, find emails, dump them in a Google Sheet, send a cold email. Reply rate is near zero. Every email sounds the same because you know nothing about each business except its name and category. You have a list of contacts, not a list of *people with the problem you solve*.

**This is the fix when:** you have at least one past client (or a very clear case study, even your own TitanStudy setup) where you know what they paid for and why, and you want fewer, better leads with a reason to contact each one.

**This is NOT the fix when:** you have zero clients and no clear offer yet (you can't clone a client you don't understand), or you just need volume for a simple, cheap offer where a basic list really is enough.

## 2. Before you start
- **A written "client fingerprint"** of one real client - template in `build/client-fingerprint.md`. Free, just your brain and maybe a call with the client.
- **Your n8n** at https://flow.titanstudy.com (self-hosted, so no extra fee). Docs: https://docs.n8n.io
- **An LLM API key** for the AI Agent node - e.g. Anthropic (https://console.anthropic.com) or OpenAI (https://platform.openai.com). This costs a little money per run (pennies per lead if you keep the depth limit low).
- **Free research sources** the agent may use: Google search results (via SerpAPI free tier, https://serpapi.com - 100 searches/month free), company websites, job boards like Indeed/LinkedIn Jobs, BuiltWith free lookup (https://builtwith.com) for tech stack, Google reviews.
- **A Google Sheet** (free, https://sheets.google.com) to store leads, scores and evidence.
- The prompt and scoring rubric in `build/` - copy-paste ready.

You can do steps 1-4 below with **no money, no API key, no server** - just a doc and manual Googling. The automation (step 5+) needs the API key.

## 3. Step-by-step
1. **Write the client fingerprint first.** Fill in `build/client-fingerprint.md` for your best client: industry, size, services, software they used, the exact problem, *why it hurt enough to pay*, the buying trigger (what happened that week that made them act), and what made them a good client (paid on time, quick to decide, etc.). If you can't fill "why it hurt" - ask the client. Don't build anything until this is honest.
2. **Turn the fingerprint into a clue map.** For each fact, write "if I see X at a prospect → next I check Y". Example: "uses the same old booking software → check their job ads for admin/data-entry roles". Aim for 5-8 clues. The template's clue table does this.
3. **Set the boundaries.** Write down: max depth (e.g. 3 hops of clues per company), allowed sources (website, job boards, reviews, LinkedIn public posts, news), a max of ~8 searches per company, and the stop rule ("stop when score ≥ 70 or after 3 hops with no new clue").
4. **Do 5 prospects by hand.** Act as the agent yourself, follow the clue map, score each with `build/lead-scoring-rubric.md`. This tests whether your clues are real before you pay for API calls. If your hand-picked leads look weak, fix step 1 - not the automation.
5. **Build it in n8n** (graph, not a line):
   - **Manual Trigger** or **Schedule Trigger** → **Google Sheets** (read "seed prospects": companies that look similar on the surface, from Google Maps/Apollo).
   - **Loop Over Items** (one company at a time).
   - **AI Agent** node with the system prompt from `build/clue-research-agent-prompt.md`, an LLM chat model sub-node, and tools: **SerpAPI** tool (or HTTP Request Tool to a search API) and **HTTP Request Tool** to fetch web pages. Set the agent's max iterations to ~8 - that's your depth/budget boundary in code.
   - **Structured Output Parser** so the agent returns JSON: clues found, evidence links, the five sub-scores, total, summary, outreach angle.
   - **IF** node: total score ≥ 70 → **Google Sheets** "Qualified" tab; else → "Parked" tab with the reason.
6. **Review the evidence, not just the score.** Open each qualified row and click the evidence links. Only then write/send outreach using the angle the agent proposed.
7. **Feed results back.** When a lead replies or books a call, note which clue led to it. Clues that never convert get removed; clues that do get more weight.

## 4. Testing
- **Thinking test:** "Could I explain to a stranger why each qualified lead *probably has my client's problem* - pointing at evidence - and not just that they *look like* my client?" If the answer for any lead is "well, same industry and size", it isn't qualified.
- **Build test:** run the workflow on 3 companies, including one you *know* is a bad fit. Good output: the bad-fit company scores low with a clear reason ("no shared software, no manual-work hiring, no growth signal"); the good ones have 2+ clues with links, and different research paths (one went via job ads, another via expansion news). If all three took the identical path, you built a script again.
- **Boundary test:** check the execution log - no company should use more than your max searches. If one hit the limit every time, your stop rule is too vague.

## 5. How this exact example was applied
*(Worked example on your agency lead-gen. The client below is an example of the kind of client a tutoring-site builder lands first - swap in your real one.)*

**Seed client:** a local tutoring centre with 2 sites and ~15 tutors. Before you, they took bookings by phone and WhatsApp, then an admin copied every booking into a spreadsheet and into the tutors' Google Calendars by hand, and chased unpaid invoices manually. **Why it hurt enough to pay:** the admin spent ~10 hours a week on it and double-bookings were losing them parents. **Buying trigger:** they had just opened a second location and the admin couldn't keep up. You built an n8n flow: **Webhook** (booking form) → **Google Sheets** → **Google Calendar** → **Stripe** invoice → **Gmail** reminder.

**Before (the script):**
`Manual Trigger → HTTP Request (Google Maps search "tutoring centre" + city) → Code (extract name, site, phone) → HTTP Request (email finder) → Google Sheets (append)` → 250 rows, same email to all, ~0.5% replies.

**After (the clue-follower):**
`Manual Trigger → Google Sheets (seed list) → Loop Over Items → AI Agent (clue prompt + SerpAPI tool + HTTP Request Tool, max 8 iterations) → Structured Output Parser → IF (score ≥ 70) → Google Sheets "Qualified" / "Parked"`

Clue map that came straight from the fingerprint:
| If the agent sees... | ...it next checks |
|---|---|
| "Book by phone/WhatsApp", no online booking on site | job ads for admin/receptionist doing scheduling |
| Job ad mentions "updating spreadsheets", "managing tutor timetables" | who runs operations (LinkedIn/About page) and their recent posts |
| "New centre opening" / second address on site | Google reviews for complaints about bookings or no-shows |
| Reviews mention "hard to reschedule", "never got a reply" | urgency → high; craft angle around it |

Result for one prospect, "Bright Minds Tuition": no online booking (clue) → Indeed ad "Admin assistant – manage tutor schedules across sites" (clue) → website news "opening in Stockport this September" (growth branch) → 2 reviews complaining about missed lessons. Scores: similarity 22/25, pain 20/25, urgency 17/20, decision-maker access 9/15 (owner named, no direct email), confidence 13/15 = **81 → qualified**. Outreach angle: *"Saw you're opening Stockport and hiring someone to juggle tutor timetables across sites - a centre I worked with had exactly that setup and got ~10 admin hours a week back by automating bookings. Worth a 15-min look before the new hire starts?"*

Another prospect went down a totally different path (modern booking app already in place → no clue → parked at score 31 after 2 hops). That's the point: different evidence, different path.

## 6. How YOU would apply it
- Can I write, in one sentence, **why my best client paid** - the pain *and* the trigger? If I'm guessing, who do I call to find out?
- What are the **3 strongest clues** that a stranger company has that same pain, and what does each one tell me to check next?
- Where is my current lead flow **a straight line** that treats every company the same?
- What is my **stop rule** - how many searches/hops per company, and what score means "enough"?
- For every lead I'm about to email, can I **point at evidence** for the pain, or am I just pattern-matching on industry?

**When this is the wrong tool: if you don't have a single client or crystal-clear case study yet, if your offer is cheap and generic enough that a plain list works, or if you need 1,000 contacts today for a volume test - use a simple linear scraper. And never use it to "fix" bad results when the real problem is that you don't understand why people buy from you; that just produces a smarter list of bad leads.**

## 7. When you want to... find businesses that have the same problem your happy customer had
1. Pick the one customer who was happiest to pay you.
2. Write down what was going wrong for them, why it hurt, and what made them finally act.
3. Write a list of "signs" another business might have the same problem (like the same old software, or hiring someone to do boring copy-paste work).
4. For each sign, write what you'd look at next if you saw it.
5. Look at a few businesses. Follow the signs one at a time. Stop after a few steps if you find nothing.
6. Give each business points: how alike, how much pain, how urgent, can you reach the boss, how sure are you.
7. Only contact the high scorers, and mention the exact thing you found about them.
8. Once this works by hand, let an AI agent in n8n do the looking for you, with the same signs and the same stop rule.
