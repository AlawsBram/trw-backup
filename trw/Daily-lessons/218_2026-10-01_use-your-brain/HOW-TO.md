# HOW-TO - Audit a prospect's business on paper before you touch AI

Applying **Use Your Brain** to **your AI-Automation agency client outreach (finding and selling to local businesses)**.

## 1. What problem this solves
**Are you facing this?** You find a local business to pitch (a dentist, a gym, a driving school), and the first thing you do is paste their website into ChatGPT and ask "what's wrong with this business and what automation should I sell them?" You get a confident-sounding list, you copy bits into your outreach message, and then on the call the owner asks "so where do you think we're losing customers?" and your mind goes blank, because *you* never actually thought about it. Or your messages all sound the same as every other AI-written cold email the owner deletes.

**This is the fix when:** you're preparing outreach, a discovery call (the first call where you find out what the business needs) or an audit, and you can't explain the business's problem in your own words without a screen.

**This is not the fix when:** you already understand the business deeply and just need grunt work done (scraping 200 leads, formatting a proposal, writing n8n code). Then AI is the right tool. This lesson is about building the thinking muscle, not banning AI from your life.

## 2. Before you start
- **A sheet of paper and a pen or pencil.** That's genuinely it. The lesson itself says: paper, pen, your brain.
- **A timer** (your phone's clock app is fine, just put it on Do Not Disturb).
- **One real prospect's website and public profiles** to look at: their site, their Google Maps listing (https://maps.google.com) and their Instagram/Facebook. Looking is allowed, asking AI is not.
- The printable sheet from this lesson: `build/paper-hourglass-audit.md` (print it or copy the layout by hand).
- **No money, no API key, no server, no AI account.** On purpose.

## 3. Step-by-step
1. **Pick one real prospect** from your lead list (for example, a local business you were about to message). Write its name at the top of the paper.
2. **Draw the hourglass.** A big hourglass shape filling the page. Top bulb = **TRAFFIC**. Narrow middle = **WEBSITE / OFFER**. Bottom bulb = **CONVERSION**. Close ChatGPT tabs now.
3. **Pass 1 - Traffic (5 minutes).** Look at their Google listing, socials, ads, reviews. In the top bulb, write every way you think people find them: Google search, Maps, Instagram, word of mouth, flyers, ads. Put a star next to the one that seems biggest and a question mark next to anything you're guessing.
4. **Pass 2 - Website / offer (5 minutes).** Open their site like a customer would, on your phone. In the middle, write: what are they selling, what's the price or "from" price, and what is the ONE thing the site wants you to do (call? book? fill a form?). If you can't tell what they want you to do in 5 seconds, write that down. That's a finding.
5. **Pass 3 - Conversion (5 minutes).** Actually try to become a customer. Click "Book". Fill the form (stop before submitting) or note what happens. In the bottom bulb, write each step it took and **circle where you would have given up** (too many fields, no online booking, "call us 9-5 only", no reply to DMs, no follow-up).
6. **Pass 4 - The actual problem (3 minutes).** Under the hourglass, finish this sentence by hand: *"The biggest leak in this business is ___, because ___."* One leak only. If you wrote three, pick the one costing them the most customers.
7. **Pass 5 - What could I improve? (3 minutes).** Next to it, write ONE fix you could build (for example: an instant SMS/email reply to every form lead, a missed-call text-back, a booking reminder flow). Write it in plain words, not tool names.
8. **Pass 6 - Your 5 questions (3 minutes).** At the bottom, write 5 questions you'd ask the owner on a call to check if your guess is right (for example "What happens to a form enquiry that comes in on Saturday?"). These are what you'll say in the meeting without AI.
9. **Only now, use AI as leverage.** Take a photo of the paper. Now you may ask AI to: research the industry's typical numbers, suggest alternative fixes you didn't think of, or polish your outreach wording. Compare its ideas to yours: where you agreed, your thinking was right; where it found something you missed, add it to the sheet in a different colour so you learn from it.
10. **Do one rep a day.** One business, one sheet, ~25 minutes. Keep the sheets in a folder. That pile is your confidence stack.

## 4. Testing
Ask yourself these, with the paper face-down and no screen:
- **"Can I explain this business's biggest leak out loud in under 30 seconds?"** If yes, you did it right.
- **"Could I ask the owner 5 smart questions right now, from memory?"** If yes, you're meeting-ready.
- **"Did any sentence on that sheet come from AI before Pass 9?"** If yes, redo it. That rep didn't count.
- **Over a week:** do the sheets get faster? Do you spot the leak in Pass 2 or 3 before you even get to Pass 4? That's the reps stacking.

## 5. How this exact example was applied
*Worked example on a typical agency prospect (a local dental clinic you'd find on Google Maps; the details are illustrative so you can see the method, swap in your real lead).*

**Before (AI-first):** The student pasted the clinic's URL into ChatGPT: *"Analyse this dental clinic and tell me what AI automation to sell them."* AI answered with a generic list: "AI chatbot, social media automation, review management, CRM integration". The outreach message became: *"Hi, I help businesses like yours leverage AI chatbots and CRM integrations to boost growth."* No reply. On the one call that did happen, the owner asked "where do you think we lose patients?" and the student had no specific answer.

**After (paper hourglass first):**
- **Traffic (top):** Google Maps listing with 140 reviews ★ (biggest), Instagram with 3 posts this year, word of mouth from existing patients. "?" next to paid ads, can't see any.
- **Website / offer (middle):** Offers check-ups, whitening, Invisalign. No prices. Only call to action = "Call us" phone number. Contact form hidden at the bottom of the "About" page.
- **Conversion (bottom):** Tried at 7:40pm: phone goes to voicemail, contact form says "we'll get back to you within 2 working days." **Circled: an evening enquiry waits up to 2 days, and people book the clinic that answers first.**
- **Biggest leak:** *"Evening and weekend enquiries go cold, because nobody replies until the next working day and the form is hard to find."*
- **One fix:** an instant reply to every enquiry with a booking link, plus a missed-call text-back. (Later, built in n8n: a **Webhook** node receiving the form → **Twilio** node sending an SMS with the booking link → **Google Sheets** node logging the lead → **Wait** node + **IF** node to send a follow-up if they haven't booked in 24h.)
- **5 questions:** "How many calls go to voicemail after 6pm?" / "What happens to a form enquiry on a Saturday?" / "Roughly what is one new patient worth to you per year?" / "Who follows up enquiries that don't book?" / "Do you know how many enquiries never turn into a booking?"
- **Then AI as leverage:** asked AI for typical dental new-patient value and lead-response research, and to tighten the wording of the message below. It also suggested appointment reminders to cut no-shows, which went on the sheet in green as a second offer.

**New outreach message (written by the student, polished by AI):** *"Hi Dr Patel, I tried to contact the clinic at 7:40pm yesterday as if I were a new patient. Voicemail, and the form says 2 working days for a reply. Most people book whichever clinic answers first. I build a simple system that texts every evening enquiry a booking link within a minute. Worth a 10-minute call this week?"*

That message is specific, proves you looked, and on the call you can talk about it without a screen, because you found it yourself.

## 6. How YOU would apply it
- **For the last 3 businesses I contacted, could I draw their hourglass from memory right now?** If not, I was pitching blind.
- **Where in my outreach process do I open AI first?** (Finding the problem? Writing the message? Prepping the call?) Move AI to *after* the paper pass in that step.
- **What are my 5 go-to discovery questions, and can I say them without notes?**
- **Is AI multiplying my thinking or replacing it?** Pick one recent AI chat and honestly label it "crutch" or "leverage".
- **If the internet died tomorrow, what could I still do for a client?** That list is your real skill. Make it longer every week.

**When this is the wrong tool: don't force the slow paper method on work that isn't about training judgment. Scraping lead lists, formatting proposals, writing n8n Code-node JavaScript, summarising a 40-minute call recording or translating a message are exactly the "outsource what makes sense to outsource" jobs the lesson says AI is for. Also, once you can do the hourglass cold in 2 minutes, you don't need the full 25-minute sheet for every lead. Do it in your head and save the paper for big prospects and for practice reps.**

## 7. When you want to... figure out what's wrong with a business yourself, before asking a computer
Steps:
1. Get a piece of paper and a pen. Close the AI chat.
2. Pick one shop or business you might want to help.
3. Draw an hourglass. Write "how people find them" at the top, "their website" in the middle, "how people become customers" at the bottom.
4. Look at the business like a customer would and fill in each part with what you see.
5. Try to become a customer. Circle the spot where you'd give up.
6. Write one sentence: "Their biggest problem is ___ because ___."
7. Write one thing you could make to fix it, and five questions you'd ask the owner.
8. Only after that, ask AI to check your ideas and add any you missed.
9. Do one of these every day. You'll get faster, you'll trust yourself more, and you'll sound like an expert when you meet a real owner.
