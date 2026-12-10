# Puzzle #176

- author: Andrei N
- date: 2026-07-30
- msg_id: 01KYT7RZYWN2XJK43F3KG2HZ9K

Puzzle me this #176: Today you are challenged to build an AI Operations Agent that can read company procedures, decide what needs to happen, and execute approved business tasks through tools.

You must:
- Build a dashboard where staff can submit an operational request
- Allow requests such as refund reviews, client onboarding, invoice follow-ups, complaint handling, or account updates
- Store company procedures and policies in Supabase using pgvector
- Retrieve the most relevant procedure before the agent takes action
- Make the agent explain which procedure it is following
- Extract all required information from the request
- Detect missing details and ask for them before continuing
- Create a step-by-step execution plan
- Connect approved tools such as Gmail, Slack, Stripe, Google Sheets, and Supabase
- Keep sensitive actions behind human approval
- Allow low-risk actions to run automatically
- Prevent the agent from using tools outside its permissions
- Validate every tool input before execution
- Store the request, retrieved context, plan, actions, approvals, and results
- Display the full execution history inside the dashboard
- Allow staff to pause, resume, cancel, or retry a task
- Detect failed actions and generate a recovery plan
- Prevent prompt injection from changing company rules or tool permissions
- Add role-based access for staff, managers, and administrators
- Show estimated cost, execution time, and risk before running the task

Here’s your clue: A useful operations agent should not simply “do what the user asks.” It must first check the company rules, understand the request, create a safe plan, and know when a human needs to approve it. Otherwise, congratulations, you have built an extremely confident employee with access to Stripe and absolutely no supervision.
