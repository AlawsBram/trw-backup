# Puzzle #191

- author: Andrei N
- date: 2026-09-08
- msg_id: 01M206MB50ZBNMYNNP30SM8CAJ

Puzzle me this #191: Today you are challenged to build an AI Visual Inventory Counter. Your goal is to let a user upload or capture an image of shelves, stock, equipment, or products and automatically identify, count, and locate the objects inside the image.

You must:
- Allow users to upload an image or take one using their device camera
- Detect multiple objects inside the image
- Draw bounding boxes around every detected object
- Display the detected object name and confidence score
- Count how many instances of each object were found
- Allow users to correct incorrectly identified objects
- Allow missed objects to be manually added
- Allow false detections to be removed
- Give every detected object coordinates within the image
- Build an inventory summary from the detections
- Compare the detected quantities against expected stock levels
- Flag missing, excess, or unexpected items
- Highlight low-confidence detections for human review
- Save the original image, detections, corrections, and final count
- Keep a history of previous scans
- Allow two scans of the same location to be compared
- Show which objects appeared, disappeared, or changed quantity
- Generate an AI summary explaining the differences between scans
- Export the verified inventory results as CSV or JSON

BONUS:
- Add live camera mode and update detections while the camera is moving
- Prevent the same physical object from being counted repeatedly across consecutive frames

Here's your clue: Asking AI "what is in this image?" is the easy version. Your application needs structured detections: object, confidence, coordinates, quantity, and verification. If twelve boxes are sitting on a shelf, "I can see several boxes" is not inventory management. It's an AI describing the bleeding obvious.

