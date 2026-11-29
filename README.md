# From Pixels to Principles

Learn interpretable physical laws (free fall, projectile motion) from video:
**video → OpenCV tracking → calibrated motion data → symbolic regression → held-out validation → export.**

## Run locally
Requires Python 3.10+ (tested on 3.12). No other system software is needed.
```
python -m venv .venv
# Windows: .venv\Scripts\activate      macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```
Optional tests: `pip install pytest` then `python -m pytest tests/ -v` (about 1–2 minutes).

## Deploy on Streamlit Community Cloud
1. Create a new GitHub repository and upload **all files from this project** (so `app.py` sits at the repo root).
2. Go to https://share.streamlit.io, sign in with GitHub, click **Create app**.
3. Choose your repository and branch, set **Main file path** to `app.py`, then click **Deploy**.
4. Share the `*.streamlit.app` URL it gives you.

## Using the app
1. **Experiment Library → "Load bundled SYNTHETIC experiments"** tracks the 12 bundled videos.
2. **Experiment Lab**: pick a bundled video or upload your own (MP4 recommended), choose the object colour, calibrate, track, save.
3. **Motion Analysis → Equation Discovery → Scientific Validation**. Discovery needs at least 4 saved experiments.

## Notes
- Videos: browsers only play H.264. Any other codec is converted automatically with ffmpeg (bundled via `imageio-ffmpeg`) and cached in `workspace/video_cache/`.
- User data is stored in `workspace/`. On Streamlit Community Cloud this storage is temporary and resets when the app restarts or sleeps.
- Equation discovery runs a genetic-programming search on CPU; the "Quick" preset takes a few minutes, and longer on the free Cloud tier.
- Limitations: polynomial function set, no lens/perspective correction, no drag. See the Methodology page.
