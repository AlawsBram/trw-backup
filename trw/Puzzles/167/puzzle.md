# Puzzle #167

- author: Andrei N
- date: 2026-07-18
- msg_id: 01KXV6JWSYCETM40DCP88MGCHC

Puzzle me this #167: Today you are challenged to build the new Lead Finder - Get Businesses in n8n

You must:

* Let the user define a business type, location, search radius, and number of results
* Convert the entered location into latitude and longitude coordinates
* Search Google Places for matching businesses within the selected area
* Fetch multiple pages of results using pagination
* Extract the business name, address, phone number, website, rating, business status, latitude, longitude, and Google Place ID
* Combine all returned pages into one clean data stream
* Remove duplicate businesses using the Google Place ID
* Detect whether each business has a website
* Route businesses with websites down one branch
* Route businesses without websites down another branch
* Save both groups into clearly separated Google Sheets outputs
* Ensure the final spreadsheet contains clean, consistent columns without duplicate records

Here’s your clue: Build this as a location-driven data pipeline. Convert the search location into coordinates first, use those coordinates to control the Places search, normalize every returned business into one structure, then deduplicate and route the records based on website availability.

