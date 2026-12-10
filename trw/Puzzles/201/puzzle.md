# Puzzle #201

- author: Andrei N
- date: 2026-10-06
- msg_id: 01M491MHNWK4QFGNCBSXCRTRFB

Puzzle me this #201: Today you are challenged to build a Smart Queue Management System for a busy business. Your goal is to decide who should be served next based on more than simply who arrived first.

You must:
- Build a live customer queue
- Allow new customers to join the queue
- Record each customer's arrival time
- Let customers choose the service they need
- Give different services different estimated durations
- Create multiple staff members
- Define which services each staff member can handle
- Build the queue-ranking algorithm yourself
- Calculate a priority score for every waiting customer
- Consider waiting time when calculating priority
- Consider appointment or walk-in status
- Support priority customers such as urgent cases
- Prevent priority customers from permanently pushing normal customers backwards
- Automatically assign the best available staff member
- Recalculate the queue whenever a customer arrives, leaves, or finishes
- Show each customer's estimated waiting time
- Show their current position in the queue
- Display which customer should be served next and explain why
- Allow staff to mark customers as Serving, Completed, No Show, or Cancelled
- Track actual service duration and use previous results to improve future wait-time estimates
- Display the queue on a separate public waiting-room screen without exposing unnecessary personal information
- Simulate at least 50 customers arriving throughout a working day

BONUS:
- Add appointments with expected arrival times
- Detect when the queue is becoming overloaded
- Recommend when additional staff should become available
- Create a simulation mode where you can speed through an entire day and compare different queue algorithms

Here's your clue: First come, first served is easy. The challenge begins when one customer needs 5 minutes, another needs 45, an appointment arrives early, an urgent customer walks in, and somebody has already been waiting for an hour. Build a scoring system that keeps the queue efficient without making it unfair.
