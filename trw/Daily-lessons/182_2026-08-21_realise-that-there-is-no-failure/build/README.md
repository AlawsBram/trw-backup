# Build - Win-or-Learn outreach kit

This is an IDEA lesson, so the build is a reusable kit, not software.

- `outreach-lesson-log.csv`: one row per outreach attempt, with a `lesson` column. Import it into Google Sheets (File → Import → Upload). The two rows are examples, so delete them.
- `win-or-learn-review.md`: a 15-minute weekly review. It checks the target, counts results, picks the most repeated lesson, and turns it into ONE change for the next version.

Optional reminder in n8n (flow.titanstudy.com): add a **Schedule Trigger** node (weekly, Sunday 18:00), connect it to a **Gmail** (or **Telegram**) node with the message "Win-or-learn review: open the log, pick ONE change", then turn the workflow on.
