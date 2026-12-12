# Oh The System Is Not Fully Automated, It Fails - TRW AI-Automation captain (name not shown in the post) (notes)

## The one idea
**Automation is a tool that makes YOU faster, not a robot that replaces your brain - so you check its output, especially at the start.** **You can only automate properly what you already understand how to do by hand.**

## Pointers
- The lesson answers a real complaint about the campus **AI Outreach system**: it **screenshots a business's website**, has **AI analyse the screenshot**, and uses that to find **friction** (things on the site that make customers give up - slow booking, no clear price, broken contact form).
- Sometimes the friction the AI finds **makes no sense**. The captain agrees: **that is true and it is expected.**
- Why it happens: the systems taught are **free or as cheap as possible**, and **cheap comes with a price**.
  - Some websites **don't load cleanly** enough to screenshot.
  - Some sites **block scrapers** (bots that grab web pages automatically).
  - Some **render differently** (look different to a bot than to a human, e.g. a cookie pop-up covers everything).
  - Sometimes the AI just gets **bad input** or gives **bad output**.
- The fix: **check it manually.** Open the website yourself and see what's really wrong.
- **"Automation" does not mean press one button and disappear.** It means: move faster, remove **repetitive work**, make the process easier.
- **The underlying lesson:** **"We can only automate properly what we understand manually."** If you can't do the job by hand, you can't tell **why** the machine failed, **how to fix it**, or whether its output was **ever good in the first place**.
- Could the system be more reliable? Yes - **better scraping infrastructure, extra checks, fallback systems (a plan B when step one fails), more validation** - but that is a **different level of complexity and money**.
- **Audit (check) your systems and results**, especially at the start - this applies to **every system**, not just this one.
- **Priority right now: money first, perfect system later.** Get cash in, get **stable**, then use the time, money and **context** (real experience of where it breaks) to make it fully autonomous.

## Explained like you're 15
Think of a **dishwasher**. It saves you loads of time - you don't scrub every plate by hand anymore. But every so often a plate comes out with dried egg still stuck on it. Maybe it was stacked weirdly, maybe the egg was baked on, maybe the water spray got blocked. Nobody sensible says "the dishwasher is useless" - and nobody sensible serves dinner on the eggy plate either. You glance at the plates as you unload, and the dodgy one gets a quick hand-wash.

The AI Outreach system is the dishwasher. It "washes" through hundreds of business websites and hands you friction points to put in your outreach messages. Most come out clean. A few come out "eggy" - the site didn't load, a pop-up covered the screen, the AI made something up. Your job is to glance at them before you "serve" them to a business owner, because sending a business owner a nonsense problem about their own website is like handing a guest a dirty plate. They notice instantly.

Here is the deeper point: you can only spot the eggy plate because **you know what a clean plate looks like** - you've washed dishes by hand. If you'd never washed a plate in your life, you wouldn't know the egg was a problem, or that it was the stacking, or how to fix it. Same with automation: if you can't find friction on a website yourself, you can't tell when the AI is wrong.

And could you buy a £2,000 dishwasher with sensors that rewashes dirty plates itself? Sure. But right now you're broke and hungry. Use the cheap dishwasher, check the plates, eat, make money. Upgrade the kitchen once you can afford it - and by then you'll know exactly which plates it always fails on.

## The things to hunt
1. **Outputs that make no sense** - a friction point that doesn't match what the business actually does, is generic ("improve your website"), or describes something that isn't on the page. Open the site and check it yourself.
2. **Bad inputs hiding behind bad outputs** - blank, half-loaded, cookie-banner-only, "Access denied" or Cloudflare "checking your browser" screenshots. If the screenshot is junk, the analysis is junk.
3. **Steps you cannot do by hand** - for each part of your automation, ask "could I do this manually and explain it?" If not, learn it manually first.
4. **Results you never audited** - especially in the first runs of any new system. Spot-check a sample before trusting it.
5. **Over-building** - catch yourself adding fallbacks, extra scrapers and fancy validation before you have paying clients. Note the idea, ship the simple version, chase money.
