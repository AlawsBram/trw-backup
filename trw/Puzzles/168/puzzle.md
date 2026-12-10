# Puzzle #168

- author: Andrei N
- date: 2026-07-19
- msg_id: 01KXXXRGWJE7ADMMP54RX5150K

Puzzle me this #168: Today you are challenged to rebuild the Find People Lead Finder in n8n

You must:

* Start with businesses already stored in Google Sheets
* Process only businesses that have not been completed
* Find the most relevant decision maker for each business
* Use a fallback search when the first search does not return reliable results
* Find and verify the decision maker’s business email
* Update the original row with the person’s details
* Mark every processed row as complete
* Handle failed searches without stopping the entire workflow
* Prevent the same business from being processed repeatedly
* Keep the final spreadsheet clean and usable for outreach

Here’s your clue: The workflow should never trust the first result blindly. Each stage must confirm that the business, person, role, and email belong together before updating the sheet.

