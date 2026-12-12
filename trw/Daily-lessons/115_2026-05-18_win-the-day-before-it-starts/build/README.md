# build/ - tools for "Win the Day Before It Starts"

This is an IDEA lesson (a mindset and planning habit), so there is no automation to build. Instead there are two reusable tools you can use tonight:

| File | What it is | How to use |
|------|-----------|-----------|
| `nightly-shutdown-sheet.md` | A printable one-page sheet for the paper method from the lesson | Print it (or copy it into a notebook). Fill in A + B at your shutdown time and C in the morning. |
| `night-list.html` | A tiny offline web tool that does the same job digitally | Double-click it to open in a browser. No install, no account, no internet needed. |

## What `night-list.html` does (each feature maps to the lesson)
- **Add tasks with tags** (Urgent / Important / Quick / estimated minutes).
- **Auto-orders the list** the way the lesson says: Urgent+Important → Important → Urgent → Other, with **quick tasks first** inside each group.
- **Checkbox = scratch it off** (strikethrough). That's the small dopamine reward.
- **"drop"** removes a task *on purpose* and counts it, so tasks never silently disappear.
- **Overload warning** if you plan more than about 6 hours (360 min) of real work.
- **"Close the day"** saves today's score to History and **carries unfinished tasks** into tomorrow's list, tagged "carried ×N". Tasks carried 3+ times get flagged so you split them or drop them.
- **Calibration** (the lesson's "reality check"): shows a 7-day average done % and tells you whether you're overplanning.
- **Print** and **Export history (JSON)** buttons.

Data lives in your browser's localStorage, on your machine only. If you clear browser data, use Export first to keep a backup.

## Your nightly 10-minute routine
1. Shutdown alarm rings → open `night-list.html`.
2. Check everything you finished is ticked. Drop anything you're deliberately not doing.
3. Click **Close the day & start tomorrow**.
4. Add tomorrow's tasks with tags. Keep the planned total under about 360 min.
5. Morning: open it, reorder by changing tags if something new came up, then work top-down.
