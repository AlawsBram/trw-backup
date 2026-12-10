# Puzzle #186

- author: Andrei N
- date: 2026-08-19
- msg_id: 01M0DAK24QEAA32S7P990X9169

Puzzle me this #186: Today you are challenged to build a Smart Document Scanner in Python. Your goal is to use a webcam or image file to detect a physical document, correct its perspective, clean the image, and extract readable text automatically.

You must:

* Build the project in Python
* Accept input from a webcam or uploaded image
* Detect the edges of a document using OpenCV
* Identify the four corners of the page
* Automatically correct perspective and flatten the document
* Crop unnecessary background around the page
* Improve readability using grayscale, contrast, and thresholding
* Allow the user to rotate the scanned document
* Extract text from the scanned page using OCR
* Display the detected text in the terminal or save it to a text file
* Support documents containing multiple lines and paragraphs
* Save the cleaned scan as an image
* Allow multiple pages to be scanned in one session
* Combine scanned pages into a single PDF
* Keep all document processing local on the computer

Here's your clue: Detect the document contour first, order the four corner points correctly, then apply a perspective transformation before attempting OCR. Clean input will produce significantly better text extraction.

