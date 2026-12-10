# Puzzle #207

- author: Andrei N
- date: 2026-11-16
- msg_id: 01M7JTFTQ2XGB7N75HGVGMA2R0

Puzzle me this #207: Today you are challenged to build an AI Employee Monitoring System using Python, OpenCV and YOLO. Your goal is to analyse a live office camera feed, detect and track employees, recognise their movements, and monitor access to designated areas in real time.

You must:
- Build the application using Python, OpenCV and YOLO
- Connect to a live webcam, IP camera or RTSP feed
- Display the camera feed with real-time detection overlays
- Detect people and draw bounding boxes around them
- Assign a temporary unique tracking ID to each person
- Track individuals as they move across consecutive frames
- Detect when someone is sitting, standing or walking
- Detect when someone leaves or returns to their workstation
- Detect visible mobile phone usage
- Allow users to draw restricted areas directly onto the camera feed
- Detect when someone enters or exits a restricted area
- Record how long someone remains inside a designated zone
- Display each tracked person's current activity
- Use different bounding-box colours for different detected activities
- Display detection confidence scores
- Record activity changes with timestamps
- Build a live event log showing movements and zone-entry events
- Generate alerts when a configured restricted-area rule is triggered
- Prevent duplicate alerts for the same ongoing event
- Display the number of people currently detected
- Save activity events locally or in a database
- Generate an activity summary from the recorded events
- Allow users to review detection errors
- Keep processing efficient enough for a live video feed
- Use consented footage, avoid facial recognition and permanent identification, and distinguish observable activity from assumptions about productivity

BONUS:
- Support multiple camera feeds
- Add a movement heatmap
- Display an activity timeline for each temporary tracking ID
- Allow users to configure monitoring zones and alert rules

Here's your clue: YOLO detects objects, OpenCV processes video frames, and Python connects everything together. The real challenge is maintaining consistent tracking IDs, recognising changes in activity over time, and detecting when someone crosses a virtual boundary. A single frame cannot reliably tell you what an employee has been doing for the past five minutes.
