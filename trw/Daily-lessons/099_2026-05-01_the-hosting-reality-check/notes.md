# The Hosting Reality Check - Guidance Professor, TRW AI-Automation (notes)

## The one idea
**Your code doesn't float in a magic "cloud". It runs on a real computer somewhere. Every hosting choice is a trade-off between convenience, cost and control. You can't have all three, so match the hosting to the project instead of defaulting to whatever feels easiest.**

## Pointers
- Beginners say their app lives "in the cloud" or "on Vercel" and can't name the **physical machine** that runs it. That's fine until **the bill arrives**, **the platform goes down**, or they need a **heavy custom automation** the platform won't allow.
- Every hosting decision trades off three things: **Convenience**, **Cost** and **Control**. You pick which one matters most.
- **Option 1 - Managed cloud** (for example **Vercel** or **Netlify**). It's like **hotel room service**.
  - You push code to **GitHub**. The platform handles **routing** (sending visitors to your app), **building**, **SSL certificates** (the padlock / https) and **scaling** (handling more visitors).
  - It's very fast and convenient, but you pay a **big premium** and give up **almost all control**.
  - You live by **their rules**: **timeout limits** (your code gets killed if it runs too long), **pricing tiers**.
  - When they have an **outage** you can't touch the hardware. You just wait.
- **Option 2 - VPS** (**Virtual Private Server**, a rented virtual computer inside a data centre). Examples are **DigitalOcean**, **Hetzner** and **AWS EC2**.
  - You get a **blank Linux terminal**. **You** install the environment, set up the **firewall** (the thing that blocks unwanted connections) and deploy the code.
  - You get **big control and privacy**, and it's **much cheaper** than managed cloud.
  - One **~$20 box** can run a **Next.js app**, your **n8n workflows** and a **Postgres database** together.
  - The catch is that **you own the uptime risk** (keeping it running). If it runs out of memory and crashes at 3 a.m., nobody comes to help. **You SSH in** (log into the server remotely from your terminal) and restart it.
- **Option 3 - Bare metal / your own hardware**. You buy a physical server or rent a dedicated physical machine.
  - You get **total ownership**, the **cheapest cost at massive scale**, and **bulletproof data privacy**.
  - It has **real physical risks**: big **upfront cost**, and if a **hard drive dies** you pay someone to walk into the server room and swap it. You're responsible for **hardware maintenance**.
- **Amateur mistake:** putting everything on managed cloud because they're scared of the command line, then complaining that a basic AI app costs **$100/month** to host.
- **Operator rule:** **match the infrastructure to the project.**
  - A fast frontend you want live in 10 seconds goes on **managed cloud**.
  - A custom AI agent or **heavy background tasks that must not time out** go on a **VPS**.
  - **Highly sensitive enterprise data at massive scale** goes on **bare metal**.
- If you understand the trade-off, you **stop overpaying** and start **architecting real infrastructure**.

## Explained like you're 15
Think of hosting like **where you sleep on a trip**. Managed cloud (Vercel, Netlify) is a **hotel**. You walk in, the bed is made, room service brings food, and someone else fixes the shower. It's super easy. But it's expensive per night, you follow their rules (checkout at 11, no cooking in the room), and if the hotel's power goes out you sit in the lobby scrolling your phone until they fix it.

A VPS is **renting an empty flat**. You get the keys and bare walls. You bring the furniture, fit the locks (the firewall) and set everything up yourself (install Linux software, deploy your code). It's far cheaper per night and you can cook, rearrange or run whatever you like, so heavy jobs that take hours are fine. But if a pipe bursts at 3 a.m., there's no front desk. You get up and fix it, which in server terms means SSH-ing in and restarting things.

Bare metal is **buying your own house**. It costs a lot upfront, but over many years it's the cheapest, and nobody else has a key, so your privacy is total. When the boiler breaks, though, you pay a plumber yourself, and you have to think about the roof, the wiring and everything else.

Nobody sensible lives in a hotel for a year, and nobody buys a house for a weekend trip. Pick based on how long you're staying, how much you're carrying and how private you need to be. Same for code: a quick landing page goes in the "hotel", a heavy automation engine goes in the "flat", and huge sensitive data goes in the "house".

## The things to hunt
1. **Can you name the machine?** For every project, write down exactly where it runs (provider, plan, region, RAM). If you can't, that's the first gap.
2. **Hunt for overpaying.** Is anything on a managed platform costing more each month than a ~$5-20 VPS would, just because it was the easy default?
3. **Hunt for timeouts.** Does any task (long AI calls, scraping, bot loops, big n8n runs) hit a platform time limit or fail on long jobs? Those belong on a VPS.
4. **Check uptime risk on anything you self-host.** Do containers auto-restart after a crash or reboot? Is there swap or headroom for memory spikes? Are there backups? Will you get an alert at 3 a.m., or find out from a user?
5. **Check the firewall and access.** On a VPS, only the needed ports should be open (22, 80, 443), and SSH should use keys, not passwords.
6. **Match each project to the right tier**: frontend goes on managed, heavy or background work goes on a VPS, and sensitive data at huge scale goes on bare metal. Write the reason down.
