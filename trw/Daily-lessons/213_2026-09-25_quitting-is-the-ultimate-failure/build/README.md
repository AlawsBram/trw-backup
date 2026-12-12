# Build - Quit Gate kit

This is an IDEA lesson, so the "build" is a set of tools you can use today to stop quitting too early.

| File | What it is | How to use it |
|---|---|---|
| `index.html` | **Quit Gate tool.** Log each week (sent, replies, positive, calls, active days). It tells you **KEEP GOING**, **NOT STARTED**, **consistency problem**, or **GATE OPEN - reassess**. Also has a "failure → data" log that refuses to save a failure without a lesson. | Double-click to open in any browser. No install, no internet, no API key. Saves in your browser (localStorage = a small storage box inside the browser). "Export CSV" downloads a backup. |
| `quit-gate-checklist.md` | Printable weekly checklist: which of the 7 kinds of quitting am I doing, do I have enough data, how to reassess one variable. | Run through it every Sunday and before any switch. |
| `outreach-log-template.csv` | Daily log columns for a Google Sheet. | Import into https://sheets.google.com (File → Import → Upload). |

**Default gate (rule of thumb, not from the lesson - the lesson only says "enough volume over enough time"):** 200+ attempts on the same setup, over 3+ weeks, with 4+ active days in every week. Change the numbers in the tool if your work is different (e.g. fewer, bigger attempts like Upwork proposals).

## Optional: weekly Quit Gate report from n8n (flow.titanstudy.com)
Not built as a file because it needs your own Google Sheet ID and Telegram credentials, but here are the exact steps:

1. Put your daily log in a Google Sheet using the columns from `outreach-log-template.csv` (one row per day).
2. In n8n, create a new workflow and add these nodes in a line:
   - **Schedule Trigger** - Rule: Weeks, Sunday, 18:00.
   - **Google Sheets** - Operation *Get Row(s)*, pick your sheet; credential = your Google OAuth2 credential.
   - **Code** (Run Once for All Items), JavaScript:
     ```js
     const MIN_VOL = 200, MIN_WEEKS = 3, MIN_DAYS = 4;
     const rows = $input.all().map(i => i.json);
     const setup = rows.length ? rows[rows.length - 1].setup_version : 'v1';
     const cur = rows.filter(r => r.setup_version === setup && Number(r.messages_sent) > 0);
     const weeks = {};
     for (const r of cur) {
       const w = weeks[r.week_number] ??= { sent: 0, replies: 0, days: 0 };
       w.sent += Number(r.messages_sent) || 0;
       w.replies += Number(r.replies) || 0;
       w.days += 1;
     }
     const list = Object.entries(weeks);
     const total = list.reduce((s, [, w]) => s + w.sent, 0);
     const replies = list.reduce((s, [, w]) => s + w.replies, 0);
     const weak = list.filter(([, w]) => w.days < MIN_DAYS).map(([k]) => k);
     const open = total >= MIN_VOL && list.length >= MIN_WEEKS && weak.length === 0;
     const verdict = total === 0 ? 'NOT STARTED - send the first batch today'
       : open ? 'GATE OPEN - reassess, change ONE variable'
       : weak.length ? `KEEP GOING - consistency problem in week(s) ${weak.join(', ')}`
       : 'KEEP GOING - not enough data yet';
     const text = `Quit Gate (${setup})\n${total}/${MIN_VOL} msgs, ${list.length}/${MIN_WEEKS} weeks\n` +
       `Reply rate: ${total ? (100 * replies / total).toFixed(1) : 0}%\n${verdict}`;
     return [{ json: { text } }];
     ```
   - **Telegram** - Operation *Send Message*, Chat ID = your own chat ID, Text = `{{ $json.text }}`. (Needs a free bot token from @BotFather in Telegram.)
3. Click *Execute workflow* once to test; you should get a message like "Quit Gate (v1) 240/200 msgs, 2/3 weeks ... KEEP GOING - not enough data yet". Then activate it.

## How to check the tool works
Open `index.html`, enter 3 weeks of 100 sent with 5 active days each → **GATE OPEN**. Change week 2 to 1 active day → **consistency problem**. Set everything to 0 → **NOT STARTED**.
