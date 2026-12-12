# Backup Fallacy - Guidance Professor, TRW AI-Automation (notes)

## The one idea
**If your data isn't in at least two different places (and one of them is with a different company), it doesn't exist.** "It's in the cloud" isn't a backup. The cloud is just someone else's computer, and they can unplug it, go bust, or lock you out tomorrow.

## Pointers
- **The disaster usually starts with one email you weren't expecting**: "account suspended for a violation", or "critical hardware failure". The dashboard goes white, the database is dead, and support says the data is **unrecoverable**.
- It happens to people who spent **weeks or months** on a project and left it all on **one cheap server** or a **default database** (whatever database came pre-set, with no extra protection).
- **The Backup Fallacy** (fallacy = a belief that sounds right but is wrong): "it's in the cloud, so it's safe". **The cloud is just someone else's computer.**
- Three ways you lose everything, and none of them are your fault: the provider **unplugs the machine**, **goes out of business**, or **locks your account by mistake**.
- **Amateurs think the job is done once the code works.** Operators know it's only done once the data can survive the server dying.
- **Build the parachute before you're in the air.** A backup plan you start *after* the crash is worth nothing.
- **Manual backups don't count.** "I download a file now and then" turns into "I last downloaded it 4 months ago". It has to be **automated**.
- **Off-site is the key word.** If your app runs on DigitalOcean, **don't keep your backups on DigitalOcean**. If they ban the account, you lose the app *and* the backups together.
- The setup is **a simple script that runs every night while you sleep**. It takes a **snapshot** (a frozen copy of the database at that moment) and sends it somewhere else: a **Cloudflare R2 bucket**, an **AWS S3** account, or even **a hard drive on your desk**.
- **Cost: about an hour, once.** That hour is the only thing standing between you and total disaster.
- **It's not "if", it's "when".** A provider *will* mess up eventually, and a server *will* fry.
- When that day comes, the amateur sits there defeated. The operator **spins up a new server, hits restore from the off-site backup, and is back in about 15 minutes**, like it was a coffee break.
- **Action: get your backups running tonight.**
- Note: the transcript is short (about 2 minutes). It gives the rule and the shape of the fix. The exact backup commands, encryption and restore testing below are my own additions to make it usable.

## Explained like you're 15
Picture a school project you've been working on for three months, and the only copy is on the school laptop. One morning the school says the laptop broke, or that your login got blocked because of "a policy issue". Your project is gone. You didn't do anything wrong. You just trusted one machine that belonged to someone else. A cloud server is exactly that school laptop: someone else's computer that you're borrowing.

The fallacy is thinking "it's on the school laptop, the school looks after it, so it's safe". They don't look after *your* work. If they wipe the laptop, they'll say sorry and move on. The fix is boring. Every night, automatically, a copy of your project gets emailed to your personal account at home. Now the school laptop can explode and you lose at most one day of work.

Two details matter. First, the copy has to go somewhere the school doesn't control. Saving a second copy on the *same* school laptop, or on the school's own shared drive, doesn't help, because if the school locks you out you lose both. Second, it has to happen without you remembering. If you have to remember, one day you won't.

Last thing: once in a while, actually open the copy at home and check it's really your project and not a blank file. A copy you've never opened is a hope, not a backup. The kid who did all this just opens the copy at home and keeps going. The kid who didn't is starting again from zero.

## The things to hunt
1. **Single-home data**: for every project, list where the data lives. If the answer is one server, one database or one provider, that project is at risk.
2. **Same-provider "backups"**: backups or snapshots stored with the same company that hosts the app (for example DigitalOcean droplet snapshots for a DigitalOcean server). These don't count as off-site.
3. **Manual backups**: any backup that only happens when you remember to click something. Replace it with a nightly scheduled job.
4. **Silent failures**: a nightly job that stopped working weeks ago and nobody noticed. Every backup run needs a "did it succeed?" alarm.
5. **Never-tested restores**: if you've never restored from the backup onto a fresh machine, you don't know that it works. Do a restore drill.
6. **Missing pieces**: the database alone often isn't enough. Hunt for the secrets and config needed to *use* it (for n8n, the **encryption key**; without it your saved credentials can't be read).
7. **"Done when the code works" thinking**: for client work, a project isn't finished until backups are automated, off-site, and tested.
