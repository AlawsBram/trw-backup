# Puzzle #196

- author: Andrei N
- date: 2026-09-22
- msg_id: 01M341ZCXGB8CNWEWED4S7KE7D

Puzzle me this #196: Today you are challenged to build a Visual Website Version Comparator. Your goal is to detect exactly what changed between two versions of a webpage and present those changes visually.

You must:
- Let the user provide two screenshots of the same webpage
- Display both versions side by side
- Add a draggable Before / After comparison slider
- Automatically align images with slightly different dimensions
- Compare the images pixel by pixel
- Generate a visual difference map
- Highlight areas that changed
- Calculate the percentage of the page that changed
- Detect whether changes happened to text, images, layout, or colours
- Draw bounding boxes around major changed regions
- Allow users to click a changed region and inspect it
- Add an Overlay mode where both versions are placed on top of each other
- Add a Difference mode showing only changed pixels
- Add zoom and pan controls
- Allow small rendering differences to be ignored using a sensitivity control
- Generate a summary of all detected changes
- Let users approve or reject individual changes
- Export a comparison report containing the before image, after image, and detected differences

BONUS:
- Accept two website URLs instead of screenshots and automatically capture both pages
- Add responsive comparisons for Desktop, Tablet, and Mobile
- Store previous comparisons and detect changes over time

Here's your clue: Don't ask AI to stare at two screenshots and guess what changed. Build the comparison algorithm yourself first. AI can explain the results afterwards, but your code should be capable of proving exactly where the pixels changed. 
