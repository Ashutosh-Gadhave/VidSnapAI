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

## Technology and workflow
Flask and Werkzeug serve the web interface; python-dotenv loads configuration. The ElevenLabs SDK generates narration, and FFmpeg renders the video.

The form saves images and text under `user_uploads/`. A separate worker polls upload folders, generates audio, renders an MP4 and writes output under `static/reels/`. `start_app.py` launches the web app and worker together.

## Prerequisites

Python 3.10+, Git, FFmpeg on PATH (libx264 and AAC), and an ElevenLabs API key with network access.

## Installation

Clone the repository and create a virtual environment:

```bash
git clone https://github.com/Ashutosh-Gadhave/VidSnapAI.git
cd VidSnapAI
python -m venv .venv
```

Activate with `.venv\Scripts\activate` on Windows or `source .venv/bin/activate` on macOS/Linux, then run `pip install -r requirements.txt`.

## Configuration

Create a `.env` file in the project root with placeholders replaced locally:

```dotenv
ELEVENLABS_API_KEY=your_elevenlabs_api_key
SECRET_KEY=your_unique_secret_key
```

Do not commit this file. The app has a development fallback for `SECRET_KEY`; use a unique value instead.

## Usage

Run `python start_app.py` from the project root, then open the local address printed by Flask.

Upload PNG or JPEG images and provide narration text. The success message indicates submission, not completed rendering; refresh the gallery after the worker finishes.

## Limitations and security

This is a local prototype, not a hardened public service. Uploads, text and generated assets are stored on disk; narration is sent to ElevenLabs. Avoid sensitive content and review provider terms.

The upload limit is 16 MB. The worker invokes FFmpeg through shell commands; input handling and deployment security need review. Dependabot reports unresolved dependency alerts.

Setup and rendering have not been independently verified in this documentation review. ElevenLabs availability, quotas and FFmpeg compatibility affect results.

## Possible improvements

Future work could include safer subprocess invocation, stronger upload validation, job status and error reporting, cleanup policies, and automated integration tests. These are proposals, not implemented features.
