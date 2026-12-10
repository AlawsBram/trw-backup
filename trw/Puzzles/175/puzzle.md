# Puzzle #175

- author: Andrei N
- date: 2026-07-29
- msg_id: 01KYPZHKJG0TW618Q5WXRNTPZD

Puzzle me this #175: Today you are challenged to build an AI Workflow Generator. Your goal is to create an application that allows users to describe a business process in plain English and automatically generates an executable n8n workflow.

You must:
- Build a clean landing page with a prompt input
- Allow users to describe any automation they want
- Let users choose integrations such as Gmail, Slack, Discord, Supabase, Stripe, OpenAI, Google Sheets, and Webhooks
- Analyse the request using AI
- Break the workflow into logical steps
- Select the correct n8n nodes for each action
- Generate valid node configurations
- Automatically connect all nodes together
- Produce a valid n8n workflow JSON file
- Display a visual flow diagram before export
- Detect missing information and ask follow-up questions
- Validate the workflow before allowing export
- Allow users to edit generated nodes
- Save previous workflows in Supabase
- Allow cloning and version history
- Generate documentation explaining how the workflow works
- Allow one-click download of the workflow JSON
- Build an execution estimate showing API calls, expected runtime, and possible costs
- Protect against prompt injection and invalid workflow generation

Here's your clue: Don't think like ChatGPT. Think like an automation architect. The AI shouldn't simply write JSON. It should understand business logic, choose the correct sequence of actions, and generate a workflow that someone could immediately import into n8n without spending the next two hours wondering why Gmail is somehow trying to trigger Stripe.
