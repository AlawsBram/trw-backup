# Puzzle #112

- author: Andrei N
- date: 2026-05-12
- msg_id: 01KREHMTH0DAMT45G4W9HWB92W

Puzzle me this #112: Today you are challenged to merge and transform data from multiple sources in n8n

You must:
- Fetch country data from an API
- Use a second data source for customer records
- Merge both datasets using a common field
- Transform and clean the returned data
- Count how many customers exist in each region
- Generate a clean summary output
- Return the final result as structured JSON

Here’s your clue: Think pipeline. Fetch > clean > merge > transform > count > summarize. Do not try to do everything in one step.

Input 1
https://restcountries.com/v3.1/all?fields=name,region,subregion

Input 2

Use mock customer data:
```
return [
{ json: { customer: "Luna Studio", country: "United Kingdom" } },
{ json: { customer: "Northline Gym", country: "Canada" } },
{ json: { customer: "Prime Dental", country: "United States" } },
{ json: { customer: "GreenFix", country: "Germany" } },
{ json: { customer: "Tokyo Labs", country: "Japan" } }
];
```
Expected output:
```
[
{
"regionCount": {
"Europe": 2,
"Americas": 2,
"Asia": 1
},
"summary": "Customer Region Summary\n\nEurope: 2\nAmericas: 2\nAsia: 1"
}
]
```
