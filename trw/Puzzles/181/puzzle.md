# Puzzle #181

- author: Andrei N
- date: 2026-08-09
- msg_id: 01KZKNFAMPP6X5H3PJ8WH843AQ

Puzzle me this #181: Today you are challenged to build a Reliable Webhook Delivery System. Your goal is to let applications send events to external services reliably, track every delivery attempt, and recover automatically when receiving servers fail.

You must:

* Build a dashboard where users can create and manage webhook endpoints
* Let each endpoint have a destination URL and signing secret
* Create different event types such as payment.completed, user.created, and subscription.cancelled
* Allow endpoints to subscribe only to selected event types
* Generate webhook events with a unique event ID
* Send event payloads to subscribed endpoints using HTTP POST requests
* Sign every webhook payload using HMAC so receiving applications can verify it
* Record the HTTP status code, response body, and delivery duration for every attempt
* Treat successful 2xx responses as delivered
* Detect failed requests, timeouts, and non-success status codes
* Automatically retry failed deliveries
* Use increasing retry delays instead of retrying constantly
* Set a maximum number of retry attempts
* Prevent the same event from being processed twice using an idempotency key
* Show Pending, Delivered, Retrying, and Failed delivery states
* Build a delivery log showing every attempt for each event
* Allow failed events to be manually replayed
* Add a test webhook feature that sends a sample event to an endpoint
* Automatically disable endpoints that repeatedly fail
* Allow disabled endpoints to be re-enabled manually
* Store endpoints, events, delivery attempts, and status history in Supabase
* Show basic delivery metrics such as success rate, failed events, average response time, and retry count

Here's your clue: Sending the HTTP request is the easy part. The real challenge is making delivery reliable when the receiving server is slow, offline, broken, or returns an error. Store every event before attempting delivery, give every event a stable ID, and treat retries as new delivery attempts for the same event. Otherwise one temporary 500 error turns your beautifully engineered integration into "we fired the webhook somewhere into the internet and hoped for the best."

