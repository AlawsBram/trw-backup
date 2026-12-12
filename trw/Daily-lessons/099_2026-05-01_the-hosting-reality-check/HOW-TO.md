# HOW-TO - Run a hosting reality check on your own stack
Applying The Hosting Reality Check to your self-hosted n8n at flow.titanstudy.com (and the TitanStudy pieces around it).

## 1. What problem this solves
**Are you facing this?** You open n8n one morning and flow.titanstudy.com doesn't load. Or a workflow that calls an AI model for every quiz question has silently stopped running overnight. Or you look at your monthly bills and you're paying for several platforms without really knowing what each one does. You're not even sure how much RAM the box running n8n has, or whether it restarts by itself after a crash.

This lesson fixes the **"I don't really know where my stuff runs or why"** problem. You list every piece, put each one on the right type of hosting (managed cloud, VPS or bare metal), and make sure anything you self-host can survive a 3 a.m. crash.

**It is the fix when** you have overpaying, timeouts, surprise outages, or no idea how something is hosted.
**It is NOT the fix when** the problem is inside your code or workflow logic (a broken node, a bad prompt, a wrong API key). Moving servers won't fix a bug.

## 2. Before you start
- **No money, no API key needed** for the audit itself.
- **SSH access** (logging into your server from a terminal) to the machine running flow.titanstudy.com. On Windows use the built-in terminal or [PuTTY](https://www.putty.org/). On Mac/Linux use the normal Terminal.
- Your **hosting provider dashboard** (for example [Hetzner Cloud](https://console.hetzner.cloud/), [DigitalOcean](https://cloud.digitalocean.com/) or [AWS EC2](https://console.aws.amazon.com/ec2/)), so you can see the plan, price and RAM.
- The dashboards of any **managed hosts** you use (for example [Vercel](https://vercel.com/dashboard) or [Netlify](https://app.netlify.com/)) for titanstudy.com.
- **Optional, free:** [UptimeRobot](https://uptimerobot.com/), a free outside service that pings your site every 5 minutes and emails you if it goes down.
- From this lesson's `build/` folder:
  - `hosting-decision-rubric.md`, the scoring sheet.
  - `vps-reality-check.sh`, a read-only health check script for your VPS. It only reads things and changes nothing.

## 3. Step-by-step
This is an IDEA lesson, so the steps are thinking passes plus one real check on your server.

1. **Make the inventory.** Open a note and list every running piece. For each one, write *what it is*, *where it runs* (provider and plan), *monthly cost*, and *what happens if it dies*. For example:
   - TitanStudy website
   - n8n (flow.titanstudy.com)
   - its database
   - the Polymarket bots
   - any scrapers
2. **Name the machine.** For each self-hosted piece, write the RAM, CPU, disk and region. If you don't know, log in and find out (step 5 does this for you).
3. **Score each piece with the rubric.** Open `build/hosting-decision-rubric.md` and answer its questions for each piece. It tells you which tier fits: **managed cloud**, **VPS** or **bare metal**.
4. **Spot mismatches.** Look for three kinds:
   - **Overpaying:** something simple on a pricey managed tier.
   - **Wrong home:** long-running or background work on a platform with timeouts.
   - **Too much DIY:** a simple static frontend you're babysitting on a VPS for no reason.
5. **Run the uptime reality check on the VPS.** Copy the script to the server and run it:
   ```bash
   scp build/vps-reality-check.sh root@YOUR_SERVER_IP:/root/
   ssh root@YOUR_SERVER_IP
   bash /root/vps-reality-check.sh https://flow.titanstudy.com
   ```
   It reports memory and swap (swap is disk space used as backup memory), disk space, recent out-of-memory kills, Docker restart policies, firewall status, SSH password login, and whether the URL answers. Each line is tagged **OK**, **WARN** or **FAIL**.
6. **Fix the FAILs first, then the WARNs.** Typical fixes:
   - Add `restart: unless-stopped` to the n8n service in `docker-compose.yml`.
   - Add a 2 GB swap file.
   - Turn on the firewall with only ports 22, 80 and 443 open.
   - Turn on provider snapshots/backups (a few dollars a month on Hetzner or DigitalOcean).
   - Set n8n to delete old execution logs so the disk doesn't fill up: `EXECUTIONS_DATA_PRUNE=true`, `EXECUTIONS_DATA_MAX_AGE=168`.
7. **Add an outside alarm.** Create a free UptimeRobot HTTP monitor on `https://flow.titanstudy.com/healthz`, which n8n's own health endpoint answers with `{"status":"ok"}`. It has to watch from *outside* your server, because a dead server can't report its own death.
8. **Write a one-line decision per piece** in your inventory. For example: "n8n stays on the VPS because of long AI runs and no timeouts; the website stays on managed hosting because it's a fast frontend." That line is your architecture.

## 4. Testing
- **Build check:** run `vps-reality-check.sh` again after the fixes. Good output has no **FAIL** lines, and every WARN is one you've chosen to accept on purpose.
- **Crash test:** run `docker restart n8n` (or reboot the VPS at a quiet time). flow.titanstudy.com should come back by itself within a minute, and UptimeRobot should email you that it was down and then back up.
- **The thinking check.** Ask yourself: *"For every piece of my stack, can I say where it runs, what it costs, why it's there instead of somewhere else, and who fixes it at 3 a.m.?"* If any answer is "not sure", you're not done.

## 5. How this exact example was applied
**Project:** self-hosted n8n at flow.titanstudy.com, which powers TitanStudy automations. A typical example is a workflow with these nodes:
- **Webhook** receives a finished quiz.
- **OpenAI / AI Agent** node writes personalised feedback.
- **Postgres** stores the result.
- **Send Email (Gmail)** emails the student.

**Before (a typical "hands-in-the-air" setup):**
| Piece | Where | Problem |
|---|---|---|
| titanstudy.com frontend | managed host | fine, but nobody wrote down why |
| n8n | a VPS, "I think 2 GB?" | no swap, Docker container started with `docker run`, so **no restart policy** |
| n8n data | SQLite file inside the container volume | no backups, and execution logs growing forever |
| Monitoring | none | first sign of a crash is a student saying "I never got my feedback" |
| Polymarket bot | same VPS as n8n | the bot's memory spikes can take n8n down with it |

**After the reality check:**
| Piece | Tier | Why / what changed |
|---|---|---|
| titanstudy.com frontend | **Managed cloud** (kept) | Fast frontend that deploys from GitHub in seconds. Convenience is worth it, and it's cheap at this size. |
| n8n | **VPS** (kept, hardened) | Long AI runs and batch quiz grading would hit managed timeouts. Moved to `docker-compose.yml` with `restart: unless-stopped`, added 2 GB swap, turned on `EXECUTIONS_DATA_PRUNE=true`, `ufw allow 22,80,443`, SSH keys only. |
| n8n data | VPS + **daily provider snapshot** | You own the uptime risk, so you own the backups too. |
| Monitoring | **UptimeRobot → /healthz** | Alerts you before a student notices. |
| Polymarket bot | its own small VPS, or a memory cap (`mem_limit: 512m`) | One noisy app can't crash the tutoring automations. |
| Bare metal | **Not used** | No massive scale and no enterprise data yet, so it would be cost and hassle for nothing. |

The result: one clear sheet that says what runs where and why, a VPS that heals itself after a crash, and an alarm that rings before customers notice.

## 6. How YOU would apply it
- Can I name the exact machine (provider, plan, RAM) under every project I run, including the bots?
- Which of my bills is a "convenience tax" I no longer need, and which is convenience truly worth paying for?
- Which of my jobs run long (AI loops, scraping, trading loops) and would die on a platform with timeouts?
- If my VPS crashed at 3 a.m. tonight, would it restart itself, would I be told, and could I restore yesterday's data?
- When I pitch an AI system to a client, can I explain in one sentence where it will be hosted and why? That builds trust and justifies your setup fee.

**When this is the wrong tool:** don't run a hosting overhaul when the real problem is a bug in a workflow, a bad prompt or an expired API key. Don't move a tiny static page off a free managed tier just to "own it". And don't jump to bare metal before you have real scale or truly sensitive enterprise data. Also, if you haven't shipped the project yet, ship it on whatever is quickest first. Run the reality check once it's live and costing you something.

## 7. When you want to... know where your stuff lives and stop it breaking or overcharging you
1. **Step 1:** Write a list of every app or bot you run.
2. **Step 2:** Next to each, write which company's computer it runs on and what it costs per month.
3. **Step 3:** Ask of each one: is it a simple website (put it on the easy "hotel" hosting), a heavy or long-running job (put it on your own rented server, the "flat"), or huge private data (your own hardware, the "house")?
4. **Step 4:** For anything on your own rented server, run the check script. Fix anything it calls FAIL.
5. **Step 5:** Make your apps restart by themselves if they crash, and turn on backups.
6. **Step 6:** Sign up for a free website-watcher (UptimeRobot) so you get an email if your site goes down.
7. **Step 7:** Write one sentence per app explaining why it lives where it lives. Now you know your setup instead of guessing.
