# VidSnapAI

VidSnapAI is a simple Flask-based app that turns uploaded images and narration text into short video reels.

## Features
- Upload one or more images
- Add narration text
- Generate an audio narration with ElevenLabs
- Render a short reel video with FFmpeg
- View generated reels in a gallery

## Project structure
- `main.py` - Flask web app
- `generate_process.py` - background reel processing queue
- `text_to_audio.py` - ElevenLabs text-to-speech integration
- `start_app.py` - launches the web app and processor together
- `templates/` - HTML templates
- `static/` - CSS and generated reels
- `user_uploads/` - uploaded images and generated assets

## Requirements
Python 3.10+

Install dependencies:

```bash
pip install -r requirements.txt
```

## Environment variables
Create a `.env` file in the project root with your ElevenLabs API key:

```env
ELEVENLABS_API_KEY=your_api_key_here
```

## Run locally
Start the app:

```bash
python start_app.py
```

Then open:

```text
http://127.0.0.1:5000/
```

## Notes
- FFmpeg must be installed and available on your PATH.
- The app uses the local `user_uploads` folder for generated assets.
