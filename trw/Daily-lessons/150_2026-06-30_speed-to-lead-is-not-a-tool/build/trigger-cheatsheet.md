# Trigger cheat-sheet - where the lead knocks and how n8n catches it

| Lead source | How n8n catches it | Difficulty | Check before quoting |
|---|---|---|---|
| Website form (Webflow, WordPress, custom) | **Webhook** node; point the form's webhook / form action at it | Easy | Can the site builder send webhooks on their plan? (Webflow form webhooks, WP plugin, etc.) |
| Cal.com booking | Cal.com Settings -> Developer -> Webhooks -> n8n **Webhook** node (or n8n's Cal.com Trigger node) | Easy | Which event: booking created, rescheduled, cancelled |
| Calendly booking | n8n **Calendly Trigger** node | Easy-medium | Webhooks need a paid Calendly plan |
| Typeform | n8n **Typeform Trigger** node or Typeform webhook -> Webhook node | Easy | Which form IDs |
| Email enquiries | **Email Trigger (IMAP)** or **Gmail Trigger** node | Easy-medium | Filter out spam/newsletters (IF node or AI classifier) |
| Facebook / Instagram lead ads | n8n **Facebook Lead Ads Trigger** node | Medium | Meta app + page permissions |
| Instagram / Facebook DMs | n8n **Facebook Trigger** node (Instagram / Page messages) via a Meta app, or a third-party connector | Hard | Meta app review, business verification, 24h messaging window rules |
| WhatsApp | n8n **WhatsApp Trigger** + **WhatsApp** (send) nodes via Meta **WhatsApp Cloud API**, or a third-party provider | Hard | Business verification, phone number migration, template-message rules, per-conversation pricing |
| Phone calls | Missed-call / call-tracking provider webhook (e.g. Twilio) -> Webhook node | Medium-hard | Number porting or forwarding; cost per minute |

**Same back half for every trigger:** Set node (clean fields: name, contact, message, source, time) -> fast response (AI call / WhatsApp reply / SMS / email) -> Google Sheets or CRM -> team alert -> log reply time so you can show the owner the before/after.

Links: n8n docs https://docs.n8n.io - Meta for Developers https://developers.facebook.com - WhatsApp Cloud API https://developers.facebook.com/docs/whatsapp/cloud-api - Cal.com docs https://cal.com/docs - Typeform webhooks https://www.typeform.com/developers/webhooks/ - Vapi https://vapi.ai
