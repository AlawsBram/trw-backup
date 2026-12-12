# Build - Wake Up Call, It's Your Life

This is an IDEA lesson (mindset), so the "build" is two tools you can use today:

- `decision-card.md` - fill this in whenever you catch yourself waiting for permission. It walks you through: name the decision, collect advice for one day only, pick ONE option, write down that you own it, set the keep/tweak/switch rule *before* starting, and report back with numbers.
- `outreach-tracker.csv` - the data log for your test. Import it into Google Sheets (File -> Import -> Upload). One row per message sent. The two example rows use made-up `.test` addresses - delete them before you start.

Quick totals in Google Sheets (put these under the data, assuming the "sent" column is H through "paid" in L):
- Sent: `=COUNTIF(H:H,"yes")`
- Positive replies: `=COUNTIF(J:J,"yes")`
- Calls booked: `=COUNTIF(K:K,"yes")`
- Reply rate: `=COUNTIF(I:I,"yes")/COUNTIF(H:H,"yes")`

Optional upgrade on flow.titanstudy.com: Schedule Trigger (daily, 9pm) -> Google Sheets "Get Many Rows" -> Code node that counts the yes values -> Telegram/Gmail node that sends you "Day X: sent / replies / calls". That way the numbers come to you, and you judge the path on data, not on mood.
