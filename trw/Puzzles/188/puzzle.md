# Puzzle #188

- author: Andrei N
- date: 2026-08-27
- msg_id: 01M11ZESKEBNHBMK80X2C7B7S7

Puzzle me this #188: Today you are challenged to build a real-time collaborative workspace. Your goal is to let multiple users open the same page and work together live without refreshing.

You must:
- Create a shared workspace that can be opened by multiple users at the same time
- Generate a unique workspace ID
- Show who is currently online
- Display each user’s live cursor position
- Let users create, move, edit, and delete sticky notes
- Sync every change instantly between connected users
- Use Supabase Realtime or WebSockets for synchronization
- Give each connected user a temporary name and avatar
- Show when another user is editing a note
- Prevent two users from accidentally overwriting each other’s changes
- Handle users disconnecting and reconnecting
- Restore the latest workspace state after refresh
- Add optimistic updates so interactions feel instant
- Show connection status such as Connected, Reconnecting, or Offline
- Save the final workspace state to the database
- Make the experience work across two separate browser windows or devices

Here's your clue: The challenge is not drawing sticky notes. The challenge is keeping several browsers synchronized while humans enthusiastically drag the same object in opposite directions. Think carefully about state, presence, conflicts, and which version of the data should win.

