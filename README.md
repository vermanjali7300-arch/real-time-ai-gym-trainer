# Real Time AI Gym Trainer

Real-time AI workout coaching and form-feedback web app built with **Streamlit**, **Computer Vision**, and **LLM-assisted coaching (Groq)**. Includes a custom landing page (`landing.py` + `hehe.html`/`hehe.css`), authentication wall, exercise detectors, ML models, and session/metrics persistence.
## Demo

https://github.com/user-attachments/assets/3324a70a-a9a1-4ce6-b030-46b31acd4310
## Features..

- **Real-Time Video Coaching:** Uses `streamlit-webrtc` and a video processor pipeline (`services/vision/exercise_video_processor.py`) for live webcam-based tracking.
- **Exercise Detection & ML Models:** Modular exercise detectors (`detectors/`) and model assets (`ml_models/`).
- **Workout Tracking & Persistence:** Session defaults, metrics syncing, and repository initialization (`services/state/`, `services/tracking/`, `services/persistence/`).
- **Auth & Landing Experience:** Login gate (`services/auth/login_wall.py`), custom HTML/CSS landing experience (`landing.py`, `hehe.html`, `hehe.css`, `static/`), and exercise previews (`images/`).

## Project Structure

```text
Real Time AI Gym Trainer/
├── main.py                  # Main Streamlit application & WebRTC session flow
├── landing.py               # Landing page / showcase integration
├── hehe.html / hehe.css     # Custom landing & contact section markup/styles
├── requirements.txt         # Python dependencies
├── detectors/               # Exercise / pose detection modules
├── ml_models/               # Trained models / weights
├── services/
│   ├── auth/                # Login wall & auth helpers
│   ├── config/              # Workout & exercise options
│   ├── persistence/         # Database init & exercise repository
│   ├── state/               # Session state defaults
│   ├── tracking/            # Metrics sync
│   ├── ui/                  # CSS & WebRTC style loaders
│   └── vision/              # VideoProcessorClass & CV pipeline
├── static/                  # Fonts, demo video, reference images, stylesheets
└── images/                  # UI / exercise preview assets



