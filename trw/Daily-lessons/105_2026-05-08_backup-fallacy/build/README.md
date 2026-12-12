# Off-site backup kit for self-hosted n8n (flow.titanstudy.com)

This kit applies the "Backup Fallacy" lesson: every night your n8n data gets encrypted and copied to a **different company** (Cloudflare R2), and you get an alarm if it ever stops.

| File | What it does |
|---|---|
| `backup.sh` | Takes a database snapshot (SQLite `.backup` or Postgres `pg_dump`), exports all workflows and credentials as JSON with `n8n export:*`, copies the config and encryption key, packs it, encrypts it with AES-256 (gpg), uploads it with rclone, checks the uploaded size, deletes old copies, and pings healthchecks.io. |
| `restore.sh` | The restore drill. It downloads the newest backup from R2, checks the checksum, decrypts it, unpacks it, counts the workflows and credentials, and prints the exact import commands. |
| `backup.env.example` | All the settings in one place. |
| `backup-audit-checklist.md` | A "2 places or it doesn't exist" audit for every project, plus a client version for agency work. |

**Tested:** I ran the full backup and restore round trip in a sandbox, with fake `docker` and a local folder standing in for R2. It printed `OK`, the checksum check passed, and it found 1 workflow and 1 credential after decrypting. I haven't run it against your real server yet. Your first real run is step 6 below.

## Install (about 1 hour, one time)
1. Create an R2 bucket: Cloudflare dashboard → R2 → Create bucket `titan-backups`. Then go to R2 → Manage API tokens → create a token with **Object Read & Write** on that bucket. Write down the Access Key ID, the Secret and the endpoint `https://<ACCOUNT_ID>.r2.cloudflarestorage.com`.
2. On the n8n server: `apt install -y rclone gpg sqlite3 curl`
3. Run `rclone config` → new remote named `r2` → type `s3` → provider `Cloudflare` → paste the key, the secret and the endpoint. Test it with `rclone lsd r2:` (you should see `titan-backups`).
4. Put the config in place:
   ```bash
   mkdir -p /etc/titan-backup /opt/titan-backup && cp backup.sh restore.sh /opt/titan-backup/
   cp backup.env.example /etc/titan-backup/backup.env && nano /etc/titan-backup/backup.env
   openssl rand -base64 32 > /etc/titan-backup/passphrase
   chmod 600 /etc/titan-backup/*
   ```
   **Copy the passphrase into your password manager now.** If the only copy is on the server, a dead server means backups you can't decrypt.
5. Find your real values with `docker ps` (container names) and `docker inspect n8n | grep -A3 Mounts` (the host data folder). If you use Postgres, set `N8N_DB_TYPE=postgres`.
6. First run: `/opt/titan-backup/backup.sh`. Good output ends with `OK: n8n-...tar.gz.gpg (... bytes, N workflows) -> r2:titan-backups/n8n`. N should match the number of workflows you see in the n8n UI.
7. Alarm: create a free check on https://healthchecks.io (period 1 day, grace 2 hours) and paste the ping URL into `HC_URL`. If a night is missed or fails, you get an email.
8. Schedule it: `crontab -e` and add
   `15 3 * * * /opt/titan-backup/backup.sh >> /var/log/titan-backup.log 2>&1`
9. Restore drill, then once a month: on your laptop (or any non-server machine) with the same rclone remote and passphrase, run
   `./restore.sh backup.env`. It passes when the checksum says `OK` and the workflow count is right. Once per quarter, do the full import into a throwaway n8n (`docker run -it --rm -p 5679:5678 n8nio/n8n`) using the printed commands, and open one workflow to check its credentials work.

## Notes
- R2 has no egress fees (you don't pay to download your own data) and has a free tier of 10 GB storage. A typical n8n backup is a few MB, so this costs £0.
- Exported credentials are still encrypted with your n8n `N8N_ENCRYPTION_KEY`. That's why the kit also copies `config` / `.env`. Without that key, the restored credentials can't be read.
- Using the same pattern for the TitanStudy site database or the trading-bot trade logs only needs a different step 1 (e.g. `mysqldump`, or copying the bot's `.db` file) and a different R2 folder.
