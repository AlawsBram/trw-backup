# Puzzle #179

- author: Andrei N
- date: 2026-08-05
- msg_id: 01KZ93MT599508KD32MYSXRVHY

Puzzle me this #179: Today you are challenged to build an offline-first Field Inspection App. Your goal is to let workers complete inspections, capture evidence, and save reports even when they have no internet connection.

You must:
- Build a mobile-first inspection interface
- Let the user create a new inspection
- Collect the site name, inspector name, date, location, and inspection type
- Create a reusable checklist with Pass, Fail, and Not Applicable options
- Let the inspector add notes to individual checklist items
- Allow photos to be attached as evidence
- Save unfinished inspections locally on the device
- Make the application continue working without an internet connection
- Clearly show whether each inspection is Saved Locally, Syncing, Synced, or Failed
- Automatically sync locally stored inspections when the internet connection returns
- Store synced inspections and images in Supabase
- Prevent the same inspection from being uploaded twice
- Detect conflicts when the same inspection has been edited on two devices
- Let the user choose which version should be kept
- Generate an overall inspection result based on failed checklist items
- Create a final inspection summary
- Allow the completed report to be exported or shared
- Show previous inspections and their sync status
- Protect completed inspections from accidental editing

Here's your clue: Do not treat internet access as guaranteed. The local device should be the temporary source of truth while offline, and the server should become the source of truth only after a successful sync. The hard part is not building the checklist. It is making sure nobody completes a two-hour inspection in a basement and loses the entire thing because one signal bar disappeared.
