# Build - Sales Call AAR kit

Two ready-to-use files for the lesson "The Importance Of An AAR":

- **index.html** - open it in any browser (double-click). It's a 10-minute AAR form for after each sales call. No internet, account, API key or money needed. It:
  - shows your 1-2 "next-call changes" from the last AAR at the top, so you read them before your call
  - asks whether you actually did last time's changes
  - flags vague answers ("went well", "seemed", "bad lead") and slips that blame someone else instead of starting with "I"
  - after 3+ AARs, counts which danger zone (discovery, talk ratio, pain, decision question, frame, tonality, silence) you miss most = your biggest leak
  - exports everything to CSV or JSON. Data stays in your browser only, so download a CSV now and then as a backup.
- **AAR-template.md** - the same questions as a plain template to paste into Google Docs or Notion if you prefer writing it there.

Optional: to log AARs into your self-hosted n8n (flow.titanstudy.com), make a Webhook node -> Set node -> Google Sheets "Append Row" node, as described in HOW-TO.md section 5.
