# Data Access Request - [Client name] x [Your agency name]

*One page. Send to the person who looks after the client's data and systems on the day the deal is agreed. Replace everything in [brackets].*

**Project:** [e.g. Weekly pipeline report - AI summary emailed to the owner every Monday]
**Requested by:** [your name], [contact]  |  **Approved by (client):** [owner/CEO name]
**Your contact (IT):** [gatekeeper name]

## 1. Exactly what data we need
| Source (system / table / sheet) | Fields needed | Fields we do NOT need | How often |
|---|---|---|---|
| [e.g. SQL Server - Candidates] | [id, stage, updated_at] | [names, emails, phone, notes] | [weekly] |
| [ ] | [ ] | [ ] | [ ] |

## 2. How we will access it (safest option first - pick one)
- [ ] **Option A - file drop:** you export a CSV of the fields above to a shared folder [daily/weekly]. No connection to your systems at all.
- [ ] **Option B - read-only replica / mirror:** a separate copy of only these tables, refreshed [nightly]. Your live system is never touched.
- [ ] **Option C - read-only user on the live system:** a dedicated login with SELECT-only permission on the tables above.

## 3. Security controls
- **Read-only.** Our system never inserts, updates or deletes anything in your systems. All results are written to a separate location we own: [Google Sheet / email].
- **One fixed IP.** Connections only from [your server IP] - please allow-list only this address.
- **Dedicated, revocable login.** The account is used only by this automation. You can disable it at any time without warning; nothing of yours breaks.
- **Encrypted in transit.** [TLS / SSL] connection only.
- **Minimal data.** No personal contact details or payment data are requested.
- **Logged.** Every query run is logged; a monthly summary is sent to you on request.
- **AI processing:** [state which AI provider processes the data, and that only the fields above are sent; or "data is anonymised before AI processing".]

## 4. What we need from you (one task)
- [ ] Create the [CSV export / replica / read-only login] in section 2 and send the details to [secure channel, e.g. password manager share - not plain email].

## 5. What you will NOT need to do
- Install, manage, monitor or maintain the automation. We handle all of it, including fixes and updates.
- Change anything in your current systems or processes.

## 6. Turning it off
Disable the login (or stop the export) and the automation stops. Within [7] days of contract end we delete all copies of your data and confirm in writing.

**Questions?** Happy to do a 15-minute call: [link or times].
