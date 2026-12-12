# HOW-TO - Redesign a website without losing its Google traffic
Applying *WILL SEO CRASH IF I UPDATE THAT WEBSITE* to **TitanStudy (titanstudy.com)**. The same method works for every client redesign you sell through the agency.

## 1. What problem this solves
**Are you facing this?** You want TitanStudy to look modern: new homepage, new quiz layout, maybe new page names like `/quizzes/gcse-maths` instead of `/gcse-maths-quiz`. But some students already find you on Google, and you're scared a redesign will make them vanish. Or a client with an ugly old site asks for a redesign, and you can't tell whether you'll break their leads.

**This IS the fix when** a site already exists, already gets some search traffic, and you're about to change its design, structure, page addresses or platform.

**This is NOT the fix when** the site is brand new with no traffic (nothing to lose, just build it well), or when traffic is already falling for other reasons, such as a Google update or a competitor. Find that cause first. This lesson protects traffic; it doesn't create it.

## 2. Before you start
All free. **No money, no API key, no server needed** (you just need Python on your laptop to run the checker).
- **Google Search Console**: https://search.google.com/search-console. You need the titanstudy.com property verified. For a client, ask them to add your Google email as a user.
- **Screaming Frog SEO Spider** (free up to 500 URLs): https://www.screamingfrog.co.uk/seo-spider/. Crawls a site and lists every page, title and broken link.
- **Ahrefs free backlink checker**: https://ahrefs.com/backlink-checker. Shows who links to the site.
- **PageSpeed Insights**: https://pagespeed.web.dev. Measures speed before and after.
- **Python 3** + `pip install requests`, to run `build/main.py`.
- A **staging** copy of the new site: a private test address such as `staging.titanstudy.com`, or the preview link from your site builder.
- Files in `build/`: `SEO-SAFE-REDESIGN-CHECKLIST.md`, `main.py`, `APPROVAL-EMAIL-TEMPLATE.md`.

## 3. Step-by-step
1. **Snapshot the old site.** Download `https://titanstudy.com/sitemap.xml` and save it as `old-sitemap.xml`. This is your list of every address Google knows. Crawl the site with Screaming Frog and export titles, H1s (the big main heading) and meta descriptions (the grey text under a Google result).
2. **Find out why it ranks.** In Search Console go to **Performance → Pages**, set the date range to the last 12–16 months and sort by Clicks. Write down the top 10 pages. Then open **Queries** and note the top 20 phrases people search for. Look at **Links** to see which pages other sites point to.
3. **Mark the untouchables.** Any page with clicks or backlinks keeps its **exact URL slug**, its main keyword in the title and H1, and at least as much useful content as before.
4. **Plan URL changes on paper.** If a slug really must change, add a line to `redirects.csv` (`old_path,new_path`) and plan a **301 redirect** (a permanent "we moved, go here" sign that also passes Google's trust to the new page). Never delete a page that gets traffic.
5. **Build on staging.** Only the staging copy gets edited. The live site stays untouched.
6. **Run the checker.** `python build/main.py --old old-sitemap.xml --new https://staging.titanstudy.com --redirects redirects.csv`. Fix every **FAIL**, decide on purpose about every **CHECK**, and run it again until there are 0 FAIL.
7. **Do the human checks.** Submit every form for real: signup, contact and quiz submit. Make sure the email or n8n webhook at flow.titanstudy.com actually fires. Click every menu item on your phone, and run PageSpeed on the top 3 pages.
8. **Get a rollback ready.** Take a full backup of the old site (files + database) and write the 3–5 steps to restore it.
9. **Get written approval.** For a client, send `APPROVAL-EMAIL-TEMPLATE.md` and wait for "Approved to publish". For TitanStudy, write yourself the same note and wait a day so you check with fresh eyes.
10. **Launch, then watch.** Remove any staging `noindex` (a tag that tells Google "don't list this page"), then re-run the checker against the live domain with `--skip-old`. Submit the new sitemap in Search Console and request indexing for the top 10 pages. Check clicks on day 3, 7, 14 and 30.

## 4. Testing
- The checker ends with **`0 FAIL`** against staging, and again against the live site after launch.
- Search Console → **Pages (indexing)** shows no new spike in "Not found (404)" in the week after launch.
- The top 10 pages' clicks after 2–4 weeks are roughly the same or higher. A small wobble in the first days is normal.
- Self-check question: *"If I deleted the new design tomorrow, could I name which pages brought the traffic, and prove every one of them still works at the same address?"* If yes, you did it right.

## 5. How this exact example was applied
**Project:** TitanStudy redesign. The pages below are an *example setup*; swap in your real Search Console numbers.

**Before (the risky plan):**
- New design moves quizzes from `/gcse-maths-quiz` to `/quizzes/gcse-maths` and deletes `/about-us`, "because nobody reads it".
- Plan: "Build it in the live site over the weekend and fix bugs as they come."
- The quiz-submit form posts to an old n8n **Webhook** node URL that the new template doesn't include.

**Investigation found (example):** Search Console Performance → Pages shows `/gcse-maths-quiz` brings about 70% of all Google clicks, for queries like "gcse maths quiz free". Ahrefs shows two school blogs link to `/about-us`.

**After (the safe plan):**
- `redirects.csv`:
  ```
  old_path,new_path
  /gcse-maths-quiz,/quizzes/gcse-maths
  /about-us,/about
  ```
  The redirects are set up as 301s (in Cloudflare Redirect Rules, the host's redirect settings, or an `.htaccess` / nginx `return 301`). `/about` keeps the content the school blogs linked to.
- The new quiz page keeps "GCSE Maths Quiz" in the `<title>` and H1, and gains a short FAQ block. The FAQ helps **AEO/GEO**: it gives Google snippets and AI tools clean answers they can quote.
- The quiz form posts to the n8n **Webhook** node again (`https://flow.titanstudy.com/webhook/quiz-submit`). It was tested with a real submission, and the **Execution log** in n8n shows it arrived.
- First checker run on staging: `[FAIL] /gcse-maths-quiz  new site returns 404` (redirect missing) and `NOINDEX tag present`. After fixing both: `0 FAIL`.
- Backup was taken and the restore steps written down. Launch happened on a quiet weekday morning, not a Friday night. The sitemap was resubmitted and clicks checked on day 3, 7, 14 and 30.

## 6. How YOU would apply it
- Which 3 pages bring most of my (or my client's) Google clicks, and do they keep the exact same address in the new design?
- What *outside* the website is helping it rank (backlinks, reviews, domain age), and does my plan accidentally throw any of it away, for example by changing domain?
- If this goes wrong at launch, how many minutes would it take me to put the old site back, and have I actually tested that?
- Do I have written approval saved, and does my wording promise a *process* rather than a ranking?
- Did I test every form, button and link myself on a phone, not just "it looked fine"?

**When this is the wrong tool: a brand-new site with no traffic has nothing to protect, so just build it well. If traffic is already crashing *before* any redesign, this checklist won't find the cause; investigate Google updates, technical errors or competitors first. And for tiny edits (fixing a typo, changing a photo) on the same URL, the full process is overkill: just check the page still loads.**

## 7. When you want to... make a website look new without Google forgetting it
1. Step 1: Find out which pages people actually arrive on from Google. Search Console tells you for free.
2. Step 2: Write down every page address the old site has, and save a copy of that list.
3. Step 3: Build the new design on a private test copy, not on the real site.
4. Step 4: Keep the same addresses for every page. If one must move, put up a permanent "moved here" redirect.
5. Step 5: Run the checker script. It tells you any old address that's now broken. Fix it until nothing fails.
6. Step 6: Try every form, button and link yourself, on your phone too.
7. Step 7: Save a full backup of the old site so you can switch back fast.
8. Step 8: Get a "yes, publish it" in writing from the owner. Never promise Google rankings, only a careful process.
9. Step 9: Publish, run the checker again, tell Google about the new sitemap, then watch the clicks for a month.
