# HOW-TO - Set up automatic off-site backups you can actually restore
Applying Backup Fallacy to your self-hosted n8n at flow.titanstudy.com.

## 1. What problem this solves
**Are you facing this?** All your automations live on one VPS (VPS = a rented virtual server). That includes the TitanStudy lead and quiz flows, your Polymarket alert flows, and every API credential you've pasted into n8n. If that host suspends your account, has a disk failure, or you break the server yourself with a bad `docker compose down -v`, all of it is gone. Rebuilding dozens of workflows from memory would take weeks, and you'd have to re-create every credential by hand.

**This is the fix when** the thing you'd lose is *data or configuration* that lives on one machine or with one provider. **It is not the fix for** uptime (backups don't stop the site going down, they make recovery fast), for bugs in your workflows, or for stuff already safely stored in someone else's system that you just read from (e.g. Polymarket's own market data).

## 2. Before you start
- **A Cloudflare account with R2** (object storage, i.e. a big online folder you write files to with code): https://dash.cloudflare.com → R2. The free tier is 10 GB, which is plenty. Cloudflare asks for a payment card to switch R2 on, but you won't be charged at this size. **It needs an R2 API key** (free, made in the dashboard).
- **rclone** (a free tool that copies files to cloud storage): https://rclone.org/install/
- **gpg** (free encryption tool, already on most Linux servers) and **sqlite3** if your n8n uses SQLite: `apt install -y gpg sqlite3 rclone curl`
- **healthchecks.io** (free alarm that emails you when a nightly job doesn't check in): https://healthchecks.io
- **SSH access** to the server running flow.titanstudy.com. No new server is needed and there's no monthly cost.
- The ready-made kit in `build/`: `backup.sh`, `restore.sh`, `backup.env.example`, `README.md`.

## 3. Step-by-step
1. **Inventory (10 min).** Write down what you'd lose: the n8n database, workflows, credentials, the **N8N_ENCRYPTION_KEY** (the secret n8n uses to lock your saved credentials), `docker-compose.yml` and `.env`. Run `docker ps` and `docker inspect n8n | grep -A3 Mounts` to see the container name and where the data folder sits on disk.
2. **Pick an off-site home at a different company.** Your server is at one host, so backups go to Cloudflare R2. Never use the same host's snapshots as your only copy.
3. **Make the bucket and key.** R2 → Create bucket `titan-backups` → Manage API tokens → Object Read & Write on that bucket.
4. **Connect rclone.** `rclone config` → new remote `r2` → `s3` → provider `Cloudflare` → paste the key, secret and endpoint. Check it with `rclone lsd r2:`.
5. **Install the kit.** Copy `backup.sh` and `restore.sh` to `/opt/titan-backup/`. Copy `backup.env.example` to `/etc/titan-backup/backup.env` and fill in the container name, DB type and data folder. Create the passphrase with `openssl rand -base64 32 > /etc/titan-backup/passphrase`, then `chmod 600 /etc/titan-backup/*`. **Save the passphrase in your password manager too.**
6. **Run it by hand once.** `/opt/titan-backup/backup.sh`. Read every line of output.
7. **Add the alarm.** Create a healthchecks.io check (period 1 day, grace 2 h) and paste its URL into `HC_URL`.
8. **Automate it.** `crontab -e` → `15 3 * * * /opt/titan-backup/backup.sh >> /var/log/titan-backup.log 2>&1` (cron = Linux's built-in timer; this line means 03:15 every night).
9. **Do the restore drill.** On your laptop, not the server, run `./restore.sh backup.env`. Then do one full import into a throwaway n8n with the commands it prints.
10. **Put a monthly reminder in your calendar** to repeat step 9 and update the date in `backup-audit-checklist.md`.

## 4. Testing
- **Backup run:** the last line says `OK: n8n-<date>.tar.gz.gpg (<bytes> bytes, N workflows) -> r2:titan-backups/n8n`, and **N matches the workflow count in the n8n UI**. `rclone ls r2:titan-backups/n8n` shows the file and its `.sha256`.
- **Alarm:** the healthchecks.io check turns green. To test the failure path, temporarily set a wrong `RCLONE_REMOTE`, run the script, and confirm you get a failure email. Then set it back.
- **Restore:** `restore.sh` prints `...gpg: OK` for the checksum and the right workflow and credential counts. In the throwaway n8n, open a workflow that uses a credential (e.g. your Telegram or OpenAI node) and it connects without asking you to re-enter keys.
- **The question to ask yourself:** *"If my host deleted my account right now, could I have flow.titanstudy.com running again on a different provider within an hour, using only my laptop, my password manager and R2?"* If you can't say yes with confidence, you're not done.

## 5. How this exact example was applied
**Before:** n8n runs in Docker on one VPS with its SQLite file at `/root/.n8n/database.sqlite`. "Backup" was a workflow export someone downloaded once, months ago. The encryption key lived only in `/root/.n8n/config` on the same machine. The single point of failure (one thing that, if it breaks, takes everything down with it) is the whole VPS.

**After:** every night at 03:15, cron runs `backup.sh`, which:
1. Snapshots the DB safely with `sqlite3 database.sqlite ".backup ..."` and checks it with `PRAGMA integrity_check`. A plain file copy while n8n is writing can give you a corrupt file.
2. Runs `n8n export:workflow --all --backup` and `n8n export:credentials --all --backup` inside the container, so each workflow becomes a JSON file you can import into *any* fresh n8n.
3. Copies `config` / `.env` / `docker-compose.yml`. **This is the piece most people forget.** Without the same `N8N_ENCRYPTION_KEY`, every restored credential is unreadable.
4. Tars everything, encrypts it with AES-256 using `gpg --symmetric`, uploads with `rclone copy` to `r2:titan-backups/n8n`, checks the uploaded size matches, deletes copies older than 30 days, and pings healthchecks.io.

Restoring onto a new server at a different host now takes: install Docker, `restore.sh`, copy in the `.env`, `docker compose up -d`, `n8n import:credentials` and `n8n import:workflow`, then point the DNS (the setting that tells the internet which server `flow.titanstudy.com` lives on) at the new IP. That's about 15 to 30 minutes, which matches the lesson's "operator" outcome. The scripts passed a full backup → upload → download → checksum → decrypt → count round trip in a test sandbox.

## 6. How YOU would apply it
- For each project (TitanStudy site DB, n8n, trading-bot trade logs and `.env`, client builds): **where does the data live, and is there a copy at a different company?**
- If my host emailed "account suspended" tonight, **which secrets** (API keys, encryption keys, wallet configs) would I be unable to get back?
- Would I **find out within 24 hours** if my backup silently stopped?
- When did I last **restore** a backup onto a different machine, rather than just look at the file list?
- For each client build I deliver, does the handover include automated off-site backups, and am I **charging for it**?

**When this is the wrong tool:** Don't build backup pipelines for throwaway experiments, for data you can re-download in minutes (public market data, scraped pages you can scrape again), or for things already version-controlled (code in GitHub is already in a second place, so just push it). Backups also don't replace security. If someone steals your server keys or your crypto wallet's private key, a backup won't get the money back. And they don't replace monitoring if your real problem is downtime rather than lost data.

## 7. When you want to... make sure you never lose all your work when a server dies
1. Write a list of everything on your server that would hurt to lose, including passwords and secret keys.
2. Make a free storage account with a **different company** from the one that runs your server.
3. Set up a small program that, every night while you sleep, makes a copy of everything on that list, locks it with a password, and sends it to that other company.
4. Keep the lock password somewhere other than the server, like your password manager.
5. Set up a free alarm that emails you if the nightly copy ever doesn't happen.
6. Once a month, pretend the server died: download the copy to your laptop, unlock it, and check your stuff is all there and works.
7. If the real disaster ever comes, rent a new server, load the copy, and you're back in about 15 minutes.
