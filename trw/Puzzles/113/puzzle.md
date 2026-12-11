# Puzzle #113

- author: Andrei N
- date: 2026-05-13
- msg_id: 01KRHE738FTBV25DKBRGHC77HB

Puzzle me this #113: Today you are challenged to build a multi-branch order routing workflow in n8n

You must:
- Use a list of customer orders as input
- Route orders into Low, Medium, and High value buckets using a Switch node
- Format a different summary for each bucket
- Merge all branches back together
- Send one combined summary message by Telegram

Here’s your clue: Calculate the order value first, then let the Switch node decide the route. Each branch should format its own section before everything is merged back into one final report.

Input data:
```
[
{
"order_id": "ORD-2001",
"customer": "Luna Studio",
"amount": 120,
"status": "completed"
},
{
"order_id": "ORD-2002",
"customer": "Northline Gym",
"amount": 450,
"status": "completed"
},
{
"order_id": "ORD-2003",
"customer": "Prime Dental",
"amount": 1250,
"status": "completed"
},
{
"order_id": "ORD-2004",
"customer": "Urban Cuts",
"amount": 80,
"status": "completed"
},
{
"order_id": "ORD-2005",
"customer": "GreenFix",
"amount": 700,
"status": "completed"
},
{
"order_id": "ORD-2006",
"customer": "Vertex Legal",
"amount": 2200,
"status": "completed"
}
]
```

Bucket rules
Low value: under £250
Medium value: £250 to £999
High value: £1000 and above

Expected output
Order Value Report

Low Value Orders:
- ORD-2001 | Luna Studio | £120
- ORD-2004 | Urban Cuts | £80

Medium Value Orders:
- ORD-2002 | Northline Gym | £450
- ORD-2005 | GreenFix | £700

High Value Orders:
- ORD-2003 | Prime Dental | £1,250
- ORD-2006 | Vertex Legal | £2,200
