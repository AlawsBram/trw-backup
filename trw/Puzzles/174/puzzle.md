# Puzzle #174

- author: Andrei N
- date: 2026-07-28
- msg_id: 01KYMFNVG6AFX0RX83G54AEAGX

Puzzle me this #174: Today you are challenged to build an AI Lead Qualification Agent for a service business. The agent must speak with website visitors, understand what they need, qualify them, and decide whether they should book a call, receive more information, or be rejected as a poor-fit lead.

You must:
- Add the agent to a landing page as a chat interface
- Ask different questions depending on the visitor’s previous answers
- Collect their name, company, service needed, budget, timeline, and main problem
- Avoid asking questions that have already been answered naturally
- Build a lead-scoring algorithm in code
- Score the lead based on budget, urgency, business type, authority, and service fit
- Classify leads as unqualified, low priority, qualified, or high priority
- Explain why each score was assigned
- Use AI to understand vague or conversational answers
- Detect objections, uncertainty, and buying intent
- Recommend the most suitable service or package
- Allow qualified leads to book a meeting
- Send unqualified leads to a relevant resource instead of wasting the sales team’s time
- Save the conversation, extracted data, score, and outcome in Supabase
- Display all leads inside an internal dashboard
- Allow the team to review and manually override the score
- Notify the sales team when a high-priority lead is detected
- Protect against prompt injection and users attempting to manipulate their score
- Keep API keys and scoring rules hidden from the frontend

Here’s your clue: The AI should understand the conversation, but it should not control the final qualification logic. Let the model extract meaning, then let your own code decide who deserves the sales team’s time. Otherwise, every visitor will mysteriously become a “high-value enterprise lead” after typing that they have a £1 million budget.
