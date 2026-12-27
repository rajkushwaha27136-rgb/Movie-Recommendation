# CineMatch: Movie Recommender

Recommends films from two signals: similar genres and similar ratings. Uses MovieLens latest-small from GroupLens.

## Features
- Hybrid of content and collaborative filtering
- Slider to balance the two
- Skips rarely rated films
- Shows why each film was picked

## Run locally
```bash
python -m venv .venv
.venv\Scripts\activate      # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Deploy (Streamlit Community Cloud)
Push this folder to a GitHub repository, open share.streamlit.io, create an app, pick the repository and set the main file to `app.py`.

## Files
- `app.py`: user interface
- `logic.py`: core processing

## Limitations
Only films with at least 20 ratings are included. Recent releases are missing.
