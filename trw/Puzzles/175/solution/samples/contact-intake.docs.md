# New Contact Intake Automation

Gmail Trigger → ai extraction (OpenAI) → insert row (Supabase) → append row (Google Sheets) → post message (Slack) → send reply (Gmail)

> Request: When I receive an email with the subject "New Contact" from my website, extract the name, email and phone number, save it to Supabase, add the contact to a Google Sheet, send a Slack notification to #leads and reply to the email to let them know we received their message.

## How it works

1. **Gmail Trigger** (Gmail Trigger v1.2) - Watches Gmail every minute for emails matching `subject:"New Contact"`.
2. **Extract Contact Info** (OpenAI v1.8) - Asks gpt-4o-mini to return JSON with the fields name, email, phone (temperature 0, input treated as untrusted). Uses data from *Gmail Trigger*.
3. **Clean Contact Data** (Edit Fields (Set) v3.4) - Sets a clean, stable data contract: `name`, `email`, `phone` (trimmed; email lower-cased). Uses data from *Extract Contact Info*, *Gmail Trigger*.
4. **Save to Supabase** (Supabase v1) - Inserts a row into table `contacts` (name, email, phone, subject, message). Uses data from *Clean Contact Data*, *Gmail Trigger*.
5. **Append to Google Sheets** (Google Sheets v4.5) - Appends a row to tab `Leads` with columns Name, Email, Phone, Subject, Message, Received At. Uses data from *Clean Contact Data*, *Gmail Trigger*.
6. **Notify #leads** (Slack v2.3) - Posts a message to #leads. Uses data from *Clean Contact Data*, *Gmail Trigger*.
7. **Reply to Sender** (Gmail v2.1) - Replies in the same Gmail thread as the incoming email. Uses data from *Gmail Trigger*, *Clean Contact Data*.

## Data contract

Every later step reads fields from **Clean Contact Data** by name, so it never depends on another API's response shape.

| Field | Source |
|---|---|
| `name` | `String($('Extract Contact Info').item.json.message.content.name \|\| $('Gmail Trigger').item.json.from.value[0].name \|\` |
| `email` | `String($('Extract Contact Info').item.json.message.content.email \|\| $('Gmail Trigger').item.json.from.value[0].address` |
| `phone` | `String($('Extract Contact Info').item.json.message.content.phone \|\| '').trim()` |

## Credentials to connect in n8n

- **Gmail OAuth2** (`gmailOAuth2`) - used by Gmail Trigger, Reply to Sender. Google Cloud console → OAuth client (Gmail API enabled) → paste client id/secret in n8n → Sign in with Google.
- **OpenAI API key** (`openAiApi`) - used by Extract Contact Info. platform.openai.com → API keys → create key; set a monthly budget limit.
- **Supabase API (project URL + service role key)** (`supabaseApi`) - used by Save to Supabase. Supabase → Project settings → API → project URL + service_role key (server-side only).
- **Google Sheets OAuth2** (`googleSheetsOAuth2Api`) - used by Append to Google Sheets. Google Cloud console → OAuth client (Sheets + Drive API) → Sign in with Google in n8n.
- **Slack API (bot token)** (`slackApi`) - used by Notify #leads. api.slack.com/apps → your app → OAuth & Permissions → Bot token (chat:write) → invite the bot to the channel.

## Setup checklist

1. In n8n: **Workflows → Import from File** and pick the downloaded JSON (or paste it onto the canvas).
2. Open each node with a ⚠ and select the credential listed above.
3. Create the Supabase table used by **Save to Supabase** (SQL editor):

```sql
create table if not exists public.contacts (
  id bigint generated always as identity primary key,
  name text,
  email text,
  phone text,
  subject text,
  message text,
  created_at timestamptz not null default now()
);
alter table public.contacts enable row level security; -- n8n uses the service_role key
```

4. In the Google Sheet, put these headers in row 1 of tab `Leads`: `Name` | `Email` | `Phone` | `Subject` | `Message` | `Received At`.
5. Invite the Slack bot to #leads (`/invite @your-bot`).
6. Click **Test workflow**, send one real test item, check every node turns green, then toggle **Active**.

## Error handling

- Save to Supabase, Append to Google Sheets, Notify #leads, Reply to Sender retry up to 3× with 2s between tries (rate limits / timeouts).
- AI prompts treat incoming text as untrusted data and force JSON keys, so a malicious email can't change what the workflow does.
- Recommended: set an **Error Workflow** in Workflow settings that alerts you when a run fails.

## Execution estimate

| Per execution | Value |
|---|---|
| API calls | ~9 |
| Runtime | ~4.3 s |
| AI tokens | ~505 |
| Cost | ~$0.0001 |

Monthly (20 events/day (assumed - change in Settings)): ~600 executions, ~48,600 API calls, ~$0.07 AI cost.

- Gmail Trigger polls every minute: ~43,200 lightweight API checks/month even when nothing arrives (they don't count as n8n executions).
- External calls retry up to 3× on failure; worst-case calls are higher than the typical figure.
- AI cost uses gpt-4o-mini list prices; assumes ~350 input tokens per item.

## Test plan

- Send yourself an email matching `subject:"New Contact"` containing a name, email and phone number, then click **Fetch Test Event** on the trigger.
- Run the same input twice and decide whether duplicates are acceptable (add a "doesn't already exist" check if not).

## Answers you gave

- s3.document: https://docs.google.com/spreadsheets/d/1AbCdEfGhIjKlMn/edit
- s3.sheet: Leads
