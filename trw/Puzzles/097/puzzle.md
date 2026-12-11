# Puzzle #97

- author: Andrei N
- date: 2026-04-24
- msg_id: 01KQ097TVH0TTSXTN9APAK9M4E

Puzzle me this #97: Today you are challenged to create an undo/redo history system for a SaaS editor

The app must:
- Let the user make changes to some content
- Track at least 5 previous states
- Allow undo and redo actions
- Disable undo or redo when no history is available

Here’s your clue: Store changes in a history stack, track a current index, and move backward or forward through the stack to update the state.
