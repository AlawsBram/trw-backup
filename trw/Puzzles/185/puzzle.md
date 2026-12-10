# Puzzle #185

- author: Andrei N
- date: 2026-08-17
- msg_id: 01M08DSX2M9XSKYR8SGK18PXCY

Puzzle me this #185: Today you are challenged to build a Gesture-Controlled Computer Interface in Python. Your goal is to use a webcam to recognise hand gestures in real time and control common computer actions without using a mouse or keyboard.

You must:

* Build the project in Python
* Capture a live webcam feed using OpenCV
* Detect and track a user's hand in real time
* Track key hand landmarks such as fingertips, joints, and palm position
* Draw the detected hand landmarks over the webcam feed
* Create at least 6 distinct hand gestures
* Move the mouse cursor using the user's index finger
* Use a pinch gesture for clicking
* Support click-and-drag using a sustained pinch
* Add gestures for scrolling and system volume control
* Smooth cursor movement to reduce shaking
* Prevent gestures from triggering repeatedly by mistake
* Require gestures to remain stable briefly before executing an action
* Display the currently detected gesture on screen
* Support both left and right hands
* Allow gesture mappings to be configured from a local JSON file
* Show the webcam FPS and keep the controls responsive
* Add keyboard controls to enable, disable, and safely exit the program
* Keep all webcam processing local to the device

Here's your clue: Track hand landmarks across multiple frames instead of making decisions from a single frame. Use landmark positions, finger states, and distance measurements to identify gestures reliably before triggering computer actions.

