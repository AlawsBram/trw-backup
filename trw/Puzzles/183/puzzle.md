# Puzzle #183

- author: Andrei N
- date: 2026-08-12
- msg_id: 01KZVA8CZAS8E5PD0SSC3J01GV

Puzzle me this #183: Today you are challenged to build an API Rate Limiter & Usage Control System. Your goal is to protect an API from excessive traffic, enforce different usage limits, and make sure one user cannot consume all available resources because apparently sharing server capacity is too sophisticated for humanity.

You must:

* Build a dashboard for monitoring API usage
* Create API keys for different users or applications
* Assign each API key to a usage plan such as Free, Pro, or Enterprise
* Give each plan different request limits
* Track every API request
* Count requests separately for each API key
* Support limits such as requests per minute, hour, and day
* Reject requests that exceed their allowed limit
* Return HTTP 429 Too Many Requests when a limit is exceeded
* Include the remaining request allowance in the API response
* Show when the current limit will reset
* Implement a real rate-limiting algorithm such as Token Bucket or Sliding Window
* Prevent users from bypassing limits by sending many requests at exactly the same time
* Allow different API endpoints to have different limits
* Give expensive endpoints stricter limits than lightweight endpoints
* Allow administrators to temporarily increase or decrease a user's limits
* Support usage quotas such as 100,000 requests per month
* Automatically block API keys that repeatedly violate configured rules
* Allow blocked keys to be re-enabled
* Record every rate-limit violation
* Store API keys, plans, usage counters, and violation history
* Build a usage dashboard showing current consumption for every API key
* Show percentage usage against each user's quota
* Display the busiest API endpoints
* Show basic metrics such as total requests, blocked requests, active API keys, average request rate, and quota usage
* Add a testing interface that can simulate bursts of API requests
* Clearly show which simulated requests were accepted and which were rate limited

Here's your clue: Do not simply count requests and reset a number every minute. Real traffic arrives in bursts, and 1,000 requests can hit your server before your beautifully designed counter has finished blinking. Use a rate-limiting algorithm that decides whether every individual request is allowed before processing it. The challenge is making the system fast, consistent, and fair even when hundreds of requests arrive at the same moment.

