# SEO-safe redesign checklist (print this, tick every box)

Use for TitanStudy or any client site that **already gets Google traffic**. Nothing goes live until every box is ticked.

## A. Investigate BEFORE you design (why does it rank?)
- [ ] Open **Google Search Console** (https://search.google.com/search-console) → Performance → Pages, last 16 months. Export it. Write down the **top 10 pages by clicks**. These are the money pages.
- [ ] Same report → Queries. Note the top 20 search phrases. The new pages must still talk about these.
- [ ] Download the current `sitemap.xml` (try `/sitemap.xml` and `/sitemap_index.xml`). Save a copy, it is your list of "addresses Google knows".
- [ ] Crawl the old site with Screaming Frog (free up to 500 URLs: https://www.screamingfrog.co.uk/seo-spider/). Save titles, meta descriptions, H1s for every page.
- [ ] Check **backlinks** (other sites linking in): Search Console → Links, plus https://ahrefs.com/backlink-checker. Note which pages the links point to.
- [ ] Check the **Google Business Profile** and reviews. Local ranking often comes from here, not from the site.
- [ ] Note domain age (https://who.is). An old domain is an asset, never change domain during a redesign.
- [ ] Run https://pagespeed.web.dev on the 3 top pages. Save scores to compare later.

## B. Build the new site safely
- [ ] Build on a **staging** address (e.g. staging.titanstudy.com), password-protected or `noindex`.
- [ ] Keep **every URL slug the same**. Only change one if you have a strong reason.
- [ ] Any slug that must change → a line in `redirects.csv` and a **301 (permanent) redirect** on the live server.
- [ ] Top pages keep their main keywords in title, H1 and body. Better content, not less content.
- [ ] Every page has a unique `<title>` and meta description.
- [ ] Structured data / schema copied across (FAQ, Course, LocalBusiness etc.) if the old site had it.

## C. Check and double check (before anyone presses publish)
- [ ] `python main.py --old <old sitemap> --new <staging url> --redirects redirects.csv` → **0 FAIL**.
- [ ] Read every CHECK line and decide on purpose.
- [ ] Submit every **form** for real (contact, signup, quiz submit, payment). The email / n8n webhook actually arrives.
- [ ] Click every button and menu link on desktop AND phone. No 404s.
- [ ] Images load, have alt text, are not 5 MB monsters.
- [ ] PageSpeed of the new top pages is equal or better than the saved scores.
- [ ] Analytics + Search Console verification tags are on the new site.

## D. Approval and rollback (protect yourself)
- [ ] **Full backup** of the old site (files + database) saved somewhere you can restore in under 15 minutes. Write the restore steps down.
- [ ] Client (or for TitanStudy: future you) has seen the staging site and replied **in writing** "approved to publish" (use APPROVAL-EMAIL-TEMPLATE.md).
- [ ] You never promised "rankings will stay the same". You promised a careful process.

## E. Launch day and after
- [ ] Remove staging `noindex` / password from the LIVE site (the #1 launch-day killer).
- [ ] `robots.txt` does NOT say `Disallow: /`.
- [ ] Re-run `main.py --old <saved old sitemap file> --new https://live-domain --skip-old` → 0 FAIL.
- [ ] Submit the new sitemap in Search Console → Sitemaps. Use URL Inspection → "Request indexing" on the top 10 pages.
- [ ] Check Search Console clicks on day 3, 7, 14, 30. A small wobble is normal. A >30% drop on a top page that does not recover in 2 weeks → investigate that page, roll back if you cannot find the cause.
