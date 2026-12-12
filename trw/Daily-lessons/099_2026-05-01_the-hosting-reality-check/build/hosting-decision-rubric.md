# Hosting Decision Rubric (Convenience vs Cost vs Control)

Use this for **each** app, bot or workflow engine you run, or for each system you're about to build for a client.

## Part A - Score the project (0 = no, 1 = a bit, 2 = yes)

| # | Question | Score |
|---|---|---|
| 1 | Does it run **long jobs** (over ~10-60 seconds), background loops, schedules or queues? (AI agents, n8n, scrapers, trading bots) | |
| 2 | Does it need **custom software** a managed platform won't allow? (Docker, Postgres, Puppeteer/Chrome, Python workers) | |
| 3 | Would the **managed bill** be clearly higher than a $5-20 VPS for the same job? | |
| 4 | Does it handle **private data** you'd rather not hand to a third-party platform? | |
| 5 | Are you **comfortable on the command line** (SSH, Docker, restarting services)? | |
| 6 | Is it **just a frontend** (landing page, static site, simple Next.js UI) you want live in seconds? | |
| 7 | Is it **massive scale** (constant heavy load, many TB) **and** handling **highly sensitive enterprise data**? | |

## Part B - Read the result
- **Q6 = 2 and Q1+Q2 ≤ 1**: use **Managed cloud** (Vercel, Netlify). Pay for convenience. Don't babysit a server for a static page.
- **Q1+Q2+Q3+Q4 ≥ 4 and Q5 ≥ 1**: use a **VPS** (Hetzner, DigitalOcean, AWS EC2). Cheap, full control. You must do Part C.
- **Q1+Q2+Q3+Q4 ≥ 4 but Q5 = 0**: still a **VPS**, but learn the basics first, or use a managed n8n/Docker host while you learn. Don't pretend you'll handle 3 a.m. crashes.
- **Q7 = 2**: look at **Bare metal** (Hetzner dedicated, OVH, or your own hardware). Only at real scale. Budget for disk failures and maintenance.

Write the decision as one sentence: *"<Project> lives on <tier> because <reason>; the trade-off I accept is <what I give up>."*

## Part C - "I own the uptime" checklist (every VPS or bare-metal box)
- [ ] Every container has `restart: unless-stopped` (or a systemd service with `Restart=always`).
- [ ] At least 1-2 GB of **swap**, and RAM headroom. No recent OOM kills (OOM means out of memory: the system killed a process because RAM ran out).
- [ ] Disk under 80% full. n8n has `EXECUTIONS_DATA_PRUNE=true`.
- [ ] Firewall on, with only 22/80/443 open. SSH uses **keys only** (`PasswordAuthentication no`).
- [ ] **Automatic backups/snapshots** on, and you've done one test restore.
- [ ] An **outside** uptime monitor (UptimeRobot, free) on the public URL or `/healthz`.
- [ ] You can write down the provider, plan, RAM, IP and how to SSH in.
- [ ] Noisy apps (bots, scrapers) have memory limits or their own box, so they can't kill the important one.

## Part D - Client version (agency use)
When you sell an AI system, add one line to the proposal:
> "Your automations run on a dedicated server we manage (<provider>, <plan>). It has no time limits on long AI tasks, it's backed up daily, and it's watched 24/7. The website stays on <managed host> for speed."

That shows you know where their system lives. Most competitors can't say that.
