# Puzzle #110

- author: Andrei N
- date: 2026-05-10
- msg_id: 01KR999FEXHH0JQBGXJVE6MVKF

Puzzle me this #110: Today you are challenged to transform and format a messy dataset in n8n

You must:
- Take the dataset below as input
- Extract only active users
- Combine all usernames into a single comma-separated string
- Wrap every username in double quotes
- Sort usernames alphabetically
- Output the final result as a single formatted text value
- Input Data
```
[
{
"username": "alex_dev",
"status": "active",
"country": "UK"
},
{
"username": "zoe_design",
"status": "inactive",
"country": "USA"
},
{
"username": "mike_sales",
"status": "active",
"country": "Canada"
},
{
"username": "emma_growth",
"status": "active",
"country": "UK"
},
{
"username": "ben_ops",
"status": "inactive",
"country": "Germany"
},
{
"username": "charlie_ai",
"status": "active",
"country": "Australia"
}
]
```
Expected Output Format
```
"alex_dev", "charlie_ai", "emma_growth", "mike_sales"
```
Here’s your clue: Don’t try to format everything at once. First filter, then extract, then sort, then combine into the final output.
