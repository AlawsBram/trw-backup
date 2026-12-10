# Puzzle #178

- author: Andrei N
- date: 2026-08-04
- msg_id: 01KZ73ZHKKCDRYWZR7VYWS0XAS

Puzzle me this #178: Today you are challenged to build a User Session Replay Tool for a website. Your goal is to record how visitors interact with a page and replay their journey so developers can understand where users become confused, stuck, or leave.

You must:
- Build a sample website with several interactive sections
- Track mouse clicks, scroll position, page navigation, form interactions, and time spent on each section
- Record each event with a timestamp
- Generate a unique anonymous session ID for every visitor
- Store the event stream in Supabase or a local database
- Avoid recording passwords, payment information, or sensitive form values
- Build a replay mode that reconstructs the user’s journey in the correct order
- Show a visible cursor moving during playback
- Recreate scrolling and clicked elements
- Add play, pause, restart, and playback-speed controls
- Display the session duration and total number of events
- Highlight rage clicks, repeated clicks, and dead clicks
- Detect sections where users stop scrolling or abandon the page
- Generate a short AI summary explaining what happened during the session
- Suggest possible usability improvements based on the recorded behaviour
- Let the user select and replay previous sessions
- Make the recording script lightweight so it does not noticeably slow down the website

Here’s your clue: Do not record the screen as a video. Record structured events and rebuild the experience during playback. The challenge is to capture enough information to understand the user journey without collecting unnecessary personal data or turning the website into digital surveillance sludge.
