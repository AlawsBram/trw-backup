# "Two places or it doesn't exist" audit

Fill in one row per project. Any row with a ✗ is a disaster waiting to happen. Fix those first.

| Project | Data that matters | Lives on (provider) | Off-site copy at (different provider) | Automated nightly? | Alarm if it fails? | Last restore drill |
|---|---|---|---|---|---|---|
| n8n (flow.titanstudy.com) | workflows, credentials, encryption key, execution DB | VPS host | Cloudflare R2 `titan-backups/n8n` | cron 03:15 | healthchecks.io | yyyy-mm-dd |
| TitanStudy site | users, quiz results, tutor prompts | | | | | |
| Trading bots | trade logs, config, research data, `.env` keys | | | | | |
| Client builds | client leads, logs, their workflows | | | | | |

## Five checks per row
1. Is there a copy with a **different company** from the host? (Snapshots from the same host don't count.)
2. Does it run **without me remembering**?
3. Will I **find out within 24 hours** if it stops?
4. Does the backup include the **secrets and config** needed to use the data (encryption keys, `.env`, compose files)? Is the passphrase stored somewhere other than the server?
5. Have I **actually restored it** onto a different machine in the last 90 days?

## Client version (agency upsell)
"Your automation stores your leads on one server. If that provider suspends the account or the hardware fails, the data is gone. I'll set up encrypted nightly off-site backups with a failure alarm and a tested restore. Recovery time goes from 'never' to about 15 minutes."
Price it as part of the build, or as a small monthly "backup and monitoring" retainer that includes a quarterly restore test with a short report.
