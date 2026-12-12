# Rate Limit Whiplash P1 - Guidance Professor, TRW AI-Automation (notes)

## The one idea
**An AI automation that works perfectly when you test it alone can fall over the moment 15 people use it at once, because LLM providers limit how much you can do *at the same time*, not just in total. The fix isn't a better prompt. Put a queue between the user's click and the API call.**

## Pointers
- **Solo testing lies to you.** When you test, your runs happen **one after another** (sequential). Real users click **at the same time**.
- It doesn't take a huge crowd. **15 people** pressing the button together can freeze the app.
- The symptom: endless loading spinners and logs full of **Error 429 - Too Many Requests** (the provider telling you to slow down).
- LLM providers measure more than total tokens (tokens are the chunks of text you pay for). They set strict caps on:
  - **Tokens per minute (TPM)**
  - **Requests per minute (RPM)**
  - **Concurrent connections** (how many calls can be open at the same moment)
- 15 users → 15 big requests in the **same millisecond** → you go straight past your **concurrency limit** → the provider rejects your traffic to protect its servers → the workflow dies.
- **What won't fix it:** better prompts, switching models, or "vibe coding" (asking an AI to patch the interface without understanding why it broke).
- **What fixes it:** **decouple** (separate) the user's action from the raw API call. **Never let a live user hit an unthrottled LLM endpoint directly** (unthrottled = nothing controls the speed).
- Add a **request queue**: Redis, **BullMQ** (a job queue library built on Redis), or the queue features of your own database.
- When the user clicks: create a small **task**, give it a **unique ID**, drop it in the queue, and **instantly** reply "processing". The UI never freezes.
- Behind the scenes a worker takes jobs at a **controlled, predictable pace**. If your API tier allows **5 at once, release exactly 5**. A messy spike of 15 becomes a **steady stream**.
- If a **429 still happens** (say someone pasted a huge block of text), the queue **catches it, waits about 2 seconds, and retries**. Nothing crashes.
- The trade-off: users might wait **a few extra seconds** during busy moments, but **no data is lost and the system never breaks**.
- **Build for the crowd, not for your own monitor.** Build systems that can cope when they get popular.

## Explained like you're 15
Think of a popular burger place with one kitchen that can cook **5 burgers at a time**. When you test it alone you walk up, order, get your burger, then order another. It works perfectly every time. Now 15 people walk in at once and all shout their orders straight at the cooks. The cooks panic, put their hands up and say "STOP, too many orders" (that's the 429 error). Nobody gets food and everybody stands there staring (the spinning wheel).

Hiring a chef who writes nicer menus won't help, and neither will changing the burger recipe (a better prompt or a different model). The kitchen still can't cook more than 5 at once. What the restaurant needs is a **counter with a ticket system**.

You order at the counter, get a ticket number straight away ("order #42, we're on it") and sit down. That's the queue with a unique ID and an instant "processing" reply. The kitchen pulls exactly 5 tickets at a time off the rail. When a burger is done, the next ticket goes in. If the grill flares up and a cook drops one, they don't close the restaurant. They wait a moment and make it again (retry after 2 seconds).

On a busy lunch rush you might wait a couple of extra minutes, but every order gets made, nobody's ticket gets lost, and the kitchen never shuts down. A good automation works the same way: the button press only hands out a ticket, and the AI calls get "cooked" at a pace the provider can handle.

## The things to hunt
1. **Direct calls:** any webhook, form, button or bot command where a user's action leads straight to an OpenAI/Claude/LLM HTTP call with nothing in between. Each of these needs a queue.
2. **Your real limits:** look up your account's RPM, TPM and concurrency for your current tier on the provider dashboard. Write down how many calls you can safely run at once.
3. **Synchronous waiting:** a user's screen waiting on the LLM answer while the request is still open. Change it to "instant job ID + processing status + check back".
4. **No 429 handling:** nodes or code with no retry, or that crash the whole run on one error. Add "catch 429 → wait ~2s → retry", with a maximum number of tries.
5. **Lost data:** if a call fails, does the user's input disappear? Every request should be saved (queued) **before** the AI is called.
6. **Only tested alone:** fire 15 requests at the same moment before you call anything "production ready". If you only tested one at a time, you haven't tested it.
