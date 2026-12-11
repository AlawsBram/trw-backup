# Puzzle #29

- author: Andrei N
- date: 2026-02-12
- msg_id: 01KH8ZHSYP8RN8M8TH321KAK5J

Puzzle me this #29: Today, you’re challenged to build an image captioning and cropping API.

You must:
- Build a FastAPI script that takes any public image URL (e.g., direct postimg.org link), downloads it, centers & crops the image, then adds a 3-word caption describing it.
- Overlay the caption (bottom-center) on the cropped image.
- Require an API key for authentication.
- Make it callable from n8n (pass the API key in headers, image URL and caption as JSON Body).
- The script must accept a direct image link, no uploads.

Here’s your clue:
Use python with
fastapi
uvicorn[standard]
pillow
opencv-python-headless
requests
numpy
python-dotenv
Deploy it on Google Cloud Run through Docker (using Google Shell) or any VPS and use postimg.org to host the initial image. Use GPT or any other LLM to craft the script.
