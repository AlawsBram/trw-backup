# Puzzle #115

- author: Andrei N
- date: 2026-05-15
- msg_id: 01KRPQ2PTDBVHBD1EBCM020GXY

Puzzle me this #115: Today you are challenged to build a human approval workflow in n8n

You must:
- Receive or create a request submission
- Send the request to Telegram with Approve and Reject buttons
- Store the request as Pending
- Use a separate Telegram Trigger workflow to capture the button click
- Route the decision into Approved or Rejected
- Update the request status and send the final notification

Here’s your clue: This is not one straight-line workflow. One workflow sends the approval request, and a second workflow listens for the human decision.

Input Data:
```
{
requestId: "REQ-1001",
type: "Expense Approval",
employee: "Alex Morgan",
amount: 185,
reason: "Client meeting travel costs"
}
```
