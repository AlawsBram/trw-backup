# Puzzle #111

- author: Andrei N
- date: 2026-05-11
- msg_id: 01KRBTAHH4MBKZ4AZBE7TFN1GK

Puzzle me this #111: Today you are challenged to build a mini business workflow in n8n

You must:
- Use a list of business orders
- Filter the orders by status
- Calculate total revenue from completed orders
- Count how many orders are pending
- Send a clean summary notification by Telegram.

Here’s your clue: Treat the workflow like a report pipeline. First get the data, then filter it, then calculate totals, then format the final message before sending it.

Input data
```
[
{
"order_id": "ORD-1001",
"customer": "Luna Studio",
"status": "completed",
"amount": 450
},
{
"order_id": "ORD-1002",
"customer": "Northline Gym",
"status": "pending",
"amount": 220
},
{
"order_id": "ORD-1003",
"customer": "Baker & Co",
"status": "completed",
"amount": 780
},
{
"order_id": "ORD-1004",
"customer": "Urban Cuts",
"status": "cancelled",
"amount": 120
},
{
"order_id": "ORD-1005",
"customer": "GreenFix",
"status": "pending",
"amount": 330
},
{
"order_id": "ORD-1006",
"customer": "Prime Dental",
"status": "completed",
"amount": 950
}
]
```
Expected summary
Daily Order Summary

Completed orders: 3
Pending orders: 2
Cancelled orders: 1
Completed revenue: £2,180

Completed customers:
- Luna Studio
- Baker & Co
- Prime Dental
