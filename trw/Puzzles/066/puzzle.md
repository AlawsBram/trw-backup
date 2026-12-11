# Puzzle #66

- author: Andrei N
- date: 2026-03-23
- msg_id: 01KMDDMXJFTRQSVD0K2WWES2VE

Puzzle me this #66: Today, you are challenged to build a secure n8n webhook intake system that helps you understand how real APIs verify trust before accepting external events.

You must:
- Create a Webhook node with Header Auth to block unauthorized requests
- Add Allowed Origins (CORS) to control which external domains are permitted to interact with your endpoint
- Extract the incoming X-Signature, X-Timestamp, and X-Event-Id headers in an Edit Fields node
- Build a signedPayload value using the timestamp and request body
- Verify request integrity by generating an HMAC with the Crypto node using a shared secret
- Compare the generated signature with the incoming X-Signature header in an IF node
- Implement a timestamp validation check (±5 minutes) to reduce replay attacks
- Return structured API responses using Respond to Webhook:
401 for signature mismatch
403 for expired or invalid timestamp
202 for accepted requests
- Ensure the workflow fails closed, meaning invalid requests are always rejected
- Keep authentication, validation, and response handling separate so the logic is easy to audit

Here’s your clue: The sender can be any app, script, backend, or external service. What matters is that it sends a timestamp, an event ID, and a signature generated from the request payload using the same shared secret your workflow uses to verify it. Treat the webhook like a guarded intake gate: first block unknown callers, then verify the signature, then verify freshness, and only then accept.

