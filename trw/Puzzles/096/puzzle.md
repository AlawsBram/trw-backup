# Puzzle #96

- author: Andrei N
- date: 2026-04-23
- msg_id: 01KPX4SNY0K87S5C7HK4WMZH4Y

Puzzle me this #96: Today you are challenged to create a draft autosave and recovery system for a SaaS app

The app must:
- Let the user enter text into an editor or form
- Automatically save progress as the user types
- Restore the saved draft on page reload
- Show a clear saved status indicator

Here’s your clue: Store the draft in localStorage on change, debounce the save action, and rehydrate the state on load.
