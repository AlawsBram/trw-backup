# Build: Set-and-Forget Guard

This lesson is an IDEA lesson, but it points to two things you can use today:

| File | What it is |
|---|---|
| `n8n/workflow.json` | An importable n8n workflow that acts as the **warning lights** (telemetry) for everything on flow.titanstudy.com |
| `maintenance-checklist.md` | The monthly **tune-up** list, plus the retainer pitch for when you sell this to clients |

## What the workflow does
1. **Error Trigger → Format error alert → Send phone alert (ntfy).** Any workflow that names this one as its *Error workflow* sends a push notification to your phone the moment it fails. The alert includes the workflow name, the node that failed, the error message and a link to the execution.
2. **Every day 07:00 → Build page checks → Ping each page → Judge page checks.** Loads titanstudy.com and `flow.titanstudy.com/healthz`. It raises an alert if a page is down (HTTP error or no response) or if it loads but is missing an expected word (a "200 OK but broken" page). On Mondays it sends a "heartbeat: all green" message, so if the Monday message never arrives, you know the monitor itself is broken.
3. **Tutor golden questions (off by default).** Sends fixed questions with known answers to your AI tutor and alerts you if an answer drifts or gets too long. This is how you catch the "worked in January, hallucinates in June" problem.

Alerts go through **ntfy.sh**, which is free and needs no account and no API key. You just need the phone app.

## Set up (about 10 minutes)
1. Install the ntfy app (Android/iOS, from https://ntfy.sh) and subscribe to a hard-to-guess topic name, e.g. `titanstudy-alerts-x9q2m7`. Anyone who knows the topic name can read it, so keep it secret.
2. In n8n: **Workflows → Add workflow → ⋯ → Import from File →** pick `n8n/workflow.json`.
3. Open **Send phone alert (ntfy)** and change the URL's topic part (`titanstudy-alerts-CHANGE-ME-7f3k9q`) to your topic.
4. Open **Build page checks** and edit the URL list.
5. Save, then switch it to **Active**.
6. Open every other workflow → **Settings → Error workflow →** choose *Set-and-Forget Guard (flow.titanstudy.com)* → Save.
7. Test it: click *Test workflow* on the Schedule trigger branch. Then temporarily change one URL to `https://titanstudy.com/this-does-not-exist-123` and run it again. You should get a "page check failed" push on your phone.
8. Optional, for tutor drift: make a small workflow `Webhook (POST /tutor-canary) → your AI tutor node(s) → Respond to Webhook` that returns the answer as text. In **Build tutor golden questions**, set `ENABLED = true` and replace `CHANGE-ME-current-price` with your real price.

## Notes
- `/healthz` is n8n's built-in health endpoint. If your reverse proxy (the server software in front of n8n, like Nginx or Caddy) blocks it, use your login page URL and `mustContain: 'n8n'` instead.
- The Error Trigger only fires for **active, automatically-triggered** runs, not when you click "Test" by hand. To test it, add a Code node that does `throw new Error('test')` to a small active workflow on a schedule.
- If the whole server goes down, this workflow goes down with it. For that case, add a free outside checker such as UptimeRobot (https://uptimerobot.com) pointing at `https://flow.titanstudy.com/healthz`. The Monday heartbeat is the backup signal: if it stops arriving, something is wrong.
