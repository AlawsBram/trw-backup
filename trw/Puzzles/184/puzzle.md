# Puzzle #184

- author: Andrei N
- date: 2026-08-13
- msg_id: 01KZY39JFJ7TZ51W6BKXAPQ6VA

Puzzle me this #184: Today you are challenged to build a Real-Time Collaborative Workspace. Your goal is to let multiple users edit the same document at the same time, see each other's activity instantly, and prevent simultaneous changes from destroying each other's work.

You must:

* Build a collaborative document editor
* Allow multiple users to open the same document simultaneously
* Give every user a unique name and session ID
* Show which users are currently online
* Display each user's live cursor position inside the document
* Show text selections made by other users
* Broadcast edits to every connected user in real time
* Make edits appear without refreshing the page
* Store documents and users in Supabase
* Use Supabase Realtime, WebSockets, or another real-time communication system
* Save document changes automatically
* Show when the document was last saved
* Prevent one user's changes from silently overwriting another user's changes
* Detect when two users edit the same section at nearly the same time
* Implement a conflict-handling strategy such as Operational Transformation, CRDTs, or version-based merging
* Keep document versions so previous states can be restored
* Show who made each change
* Build a version history timeline
* Allow users to restore an older document version
* Add comments that can be attached to selected text
* Allow users to reply to comments
* Allow comments to be resolved and reopened
* Show when another user is currently typing
* Detect when a user disconnects unexpectedly
* Remove disconnected users from the presence list
* Automatically reconnect users when their connection returns
* Make sure edits made during temporary connection problems are safely synchronized
* Add permissions such as Viewer, Editor, and Owner
* Prevent Viewers from modifying the document
* Show an activity feed containing edits, comments, joins, leaves, and restored versions

Here's your clue: Sending text between two browser tabs is easy. The difficult part begins when Alice and Bob both edit the same sentence at almost exactly the same moment. Do not simply save whichever request reaches the database last. Every edit needs enough context to be merged safely, ordered correctly, and synchronized across every connected user. Otherwise you have not built Google Docs. You have built multiplayer data loss.

