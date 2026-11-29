"""Shared UI helpers: theme, plotly template, state, small widgets."""
import os
import re
from pathlib import Path

import plotly.graph_objects as go
import plotly.io as pio
import streamlit as st

from src import video as V
from src.workflow import Library

ROOT = Path(__file__).resolve().parent.parent
WORKSPACE = Path(os.environ.get("PIXELS_WORKSPACE", ROOT / "workspace"))

# Palette (dark scientific theme). Observations are ALWAYS light markers; model predictions are ALWAYS coloured lines.
BG, PANEL, BORDER, MUTED = "#0E1621", "#152231", "#25364A", "#8FA1B5"
INK, TEAL, AMBER, PURPLE, GREY, RED = "#E6EDF3", "#2DD4BF", "#F5A524", "#A78BFA", "#7A8CA0", "#F87171"
SEQ = [TEAL, AMBER, PURPLE, "#60A5FA", "#F472B6", "#A3E635", "#22D3EE", "#FB923C"]
KIND_COLOUR = {"unconstrained": TEAL, "anchored": PURPLE}

# ``use_container_width`` was deprecated in Streamlit 1.50 in favour of ``width="stretch"``.
try:
    from streamlit import __version__ as _st_version
    _v = tuple(int(x) for x in re.findall(r"\d+", _st_version)[:2])
except Exception:                                                    # noqa: BLE001
    _v = (0, 0)
STRETCH = dict(width="stretch") if _v >= (1, 50) else dict(use_container_width=True)

_AX = dict(gridcolor="#1E2D3F", zerolinecolor=BORDER, linecolor=BORDER, ticks="outside", tickcolor=BORDER)
pio.templates["pixels"] = go.layout.Template(layout=dict(
    font=dict(family="Inter, Segoe UI, Helvetica, Arial, sans-serif", size=13, color=INK),
    colorway=SEQ, paper_bgcolor=PANEL, plot_bgcolor=PANEL, xaxis=_AX, yaxis=_AX,
    margin=dict(l=60, r=20, t=50, b=50), legend=dict(orientation="h", y=1.12, x=0),
    title=dict(font=dict(size=15))))
pio.templates.default = "pixels"

CSS = f"""
<style>
#MainMenu, footer {{visibility: hidden;}}
.block-container {{padding: 2.1rem 2rem 4rem; max-width: 1440px;}}
.stApp {{background:
    radial-gradient(ellipse at 82% 0%, rgba(45, 212, 191, .075), transparent 34rem),
    {BG};}}
h1, h2, h3, h4 {{letter-spacing: -.025em;}}
h1 {{font-weight: 700;}}
h2 {{font-weight: 650;}}
h4 {{margin-top: 1.5rem; padding-bottom: .55rem; border-bottom: 1px solid {BORDER};}}
p, li {{line-height: 1.7;}}
section[data-testid="stSidebar"] {{
    background: linear-gradient(180deg, #101B28 0%, {BG} 45%);
    border-right: 1px solid {BORDER};
}}
section[data-testid="stSidebar"] > div {{padding-top: 1.5rem;}}
.pp-sidebar-brand {{display: flex; align-items: center; gap: 13px; padding: 5px 0 18px;}}
.pp-brand-mark {{
    display: grid; place-items: center; width: 48px; height: 48px; flex: 0 0 48px;
    color: {INK}; font-size: 1rem; font-weight: 800; letter-spacing: -.08em;
    border: 1px solid #2DD4BF66; border-radius: 15px;
    background: linear-gradient(145deg, #1B3541, #152231);
    box-shadow: inset 0 1px rgba(255,255,255,.06), 0 8px 22px #0003;
}}
.pp-brand-mark span {{color: {TEAL};}}
.pp-brand-overline, .pp-nav-label {{
    color: {MUTED}; font-size: .65rem; font-weight: 700; letter-spacing: .15em;
}}
.pp-brand-name {{color: {INK}; font-size: 1.1rem; font-weight: 700; line-height: 1.12; margin-top: 3px;}}
.pp-nav-label {{margin: 1rem 0 .45rem;}}
section[data-testid="stSidebar"] div[role="radiogroup"] {{gap: .25rem;}}
section[data-testid="stSidebar"] label[data-baseweb="radio"] {{
    padding: .48rem .7rem; border: 1px solid transparent; border-radius: 10px;
    transition: background .18s ease, border-color .18s ease;
}}
section[data-testid="stSidebar"] label[data-baseweb="radio"]:hover {{
    background: rgba(255,255,255,.035); border-color: {BORDER};
}}
section[data-testid="stSidebar"] label[data-baseweb="radio"]:has(input:checked) {{
    background: linear-gradient(100deg, #2DD4BF20, #2DD4BF08);
    border-color: #2DD4BF40;
}}
section[data-testid="stSidebar"] label[data-baseweb="radio"]:has(input:checked) p {{
    color: {TEAL}; font-weight: 650;
}}
section[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {{
    color: {MUTED}; font-size: .78rem;
}}
div[data-testid="stMetric"] {{
    min-height: 108px; padding: 16px 18px; border: 1px solid {BORDER};
    border-radius: 14px; background: linear-gradient(145deg, #172635, {PANEL});
    box-shadow: 0 8px 24px rgba(0,0,0,.12);
}}
div[data-testid="stMetricLabel"] p {{
    color: {MUTED}; font-size: .7rem; font-weight: 650; letter-spacing: .09em; text-transform: uppercase;
}}
div[data-testid="stMetricValue"] {{font-weight: 700; letter-spacing: -.04em;}}
div[data-testid="stMetricDelta"] {{font-size: .8rem;}}
.pp-page-header {{padding: .2rem 0 1.2rem; margin-bottom: .65rem; border-bottom: 1px solid {BORDER};}}
.pp-page-eyebrow {{color: {TEAL}; font-size: .65rem; font-weight: 700; letter-spacing: .16em; text-transform: uppercase;}}
.pp-page-title {{margin: .35rem 0 .2rem; color: {INK}; font-size: clamp(1.65rem, 3vw, 2.15rem); font-weight: 700; letter-spacing: -.045em;}}
.pp-page-subtitle {{margin: 0; color: {MUTED}; font-size: .96rem;}}
.pp-hero {{
    position: relative; overflow: hidden; border: 1px solid #2DD4BF35;
    border-radius: 22px; padding: clamp(28px, 5vw, 56px); margin: .2rem 0 1.25rem;
    background:
        radial-gradient(ellipse at 92% 10%, rgba(45,212,191,.18), transparent 25rem),
        linear-gradient(125deg, #182938 0%, #142330 52%, #152B31 100%);
    box-shadow: 0 18px 48px rgba(0,0,0,.2);
}}
.pp-hero::after {{
    content: ""; position: absolute; width: 240px; height: 240px; right: 6%; bottom: -180px;
    border: 1px solid #2DD4BF22; border-radius: 50%;
    box-shadow: 0 0 0 28px #2DD4BF08, 0 0 0 58px #2DD4BF06;
}}
.pp-hero h1 {{position: relative; z-index: 1; margin: 12px 0 10px; max-width: 760px; font-size: clamp(2rem, 5vw, 3.45rem); line-height: 1.08; letter-spacing: -.055em;}}
.pp-hero p {{position: relative; z-index: 1; max-width: 740px; margin: 0; color: #B5C4D2; font-size: clamp(.98rem, 1.7vw, 1.12rem); line-height: 1.75;}}
.pp-kicker {{color: {TEAL}; font-size: .7rem; letter-spacing: .16em; text-transform: uppercase; font-weight: 700;}}
.pp-section-kicker {{margin-bottom: .25rem; color: {TEAL}; font-size: .66rem; font-weight: 700; letter-spacing: .14em; text-transform: uppercase;}}
.pp-section-copy {{max-width: 850px; margin: .15rem 0 0; color: #B5C4D2; line-height: 1.8;}}
.pp-section-title {{margin: 0 0 .25rem; font-size: 1.28rem; font-weight: 650; letter-spacing: -.025em;}}
.pp-badge {{display: inline-block; padding: 4px 11px; border-radius: 999px; font-size: .67rem; font-weight: 700;
           letter-spacing: .06em; margin-right: 6px; border: 1px solid transparent;}}
.pp-syn {{color: {AMBER}; border-color: {AMBER}55; background: {AMBER}1A;}}
.pp-up {{color: #34D399; border-color: #34D39955; background: #34D3991A;}}
.pp-unc {{color: {TEAL}; border-color: {TEAL}55; background: {TEAL}1A;}}
.pp-anc {{color: {PURPLE}; border-color: {PURPLE}55; background: {PURPLE}1A;}}
.pp-card {{
    height: 100%; min-height: 150px; padding: 20px; border: 1px solid {BORDER};
    border-radius: 15px; background: linear-gradient(145deg, #172635, {PANEL});
    box-shadow: 0 8px 24px rgba(0,0,0,.1);
}}
.pp-step-card {{
    height: 100%; min-height: 148px; padding: 18px 19px; border: 1px solid {BORDER};
    border-radius: 15px; background: linear-gradient(145deg, #172635, #13202C);
    transition: transform .18s ease, border-color .18s ease, box-shadow .18s ease;
}}
.pp-step-card:hover {{transform: translateY(-3px); border-color: #2DD4BF66; box-shadow: 0 12px 28px rgba(0,0,0,.16);}}
.pp-step-top {{display: flex; align-items: center; gap: 10px; margin-bottom: 15px;}}
.pp-step-index {{
    display: grid; place-items: center; width: 32px; height: 32px; border-radius: 10px;
    color: {TEAL}; background: #2DD4BF16; font-size: .75rem; font-weight: 750;
}}
.pp-step-rule {{height: 1px; flex: 1; background: linear-gradient(90deg, #2DD4BF55, transparent);}}
.pp-step-card h4 {{margin: 0 0 7px; padding: 0; border: 0; font-size: 1rem; letter-spacing: -.015em;}}
.pp-step-card p {{margin: 0; color: {MUTED}; font-size: .85rem; line-height: 1.65;}}
.pp-step {{border-left: 3px solid {TEAL}; padding: 10px 14px; margin: 8px 0; background: {PANEL}; border-radius: 0 10px 10px 0;}}
.pp-note {{border: 1px solid {AMBER}66; background: {AMBER}12; border-radius: 12px; padding: 12px 15px; font-size: .92rem;}}
div[data-testid="stExpander"] details, div[data-testid="stDataFrame"] {{
    border-color: {BORDER}; border-radius: 12px;
}}
div[data-testid="stButton"] > button, div[data-testid="stDownloadButton"] > button {{
    min-height: 2.65rem; border-radius: 10px; font-weight: 600;
    transition: transform .16s ease, border-color .16s ease, box-shadow .16s ease;
}}
div[data-testid="stButton"] > button:hover, div[data-testid="stDownloadButton"] > button:hover {{
    transform: translateY(-1px); border-color: #2DD4BF88;
    box-shadow: 0 5px 18px rgba(0,0,0,.16);
}}
div[data-testid="stButton"] > button[kind="primary"] {{
    border: 1px solid #2DD4BF66; background: linear-gradient(105deg, #19A995, #168C82);
}}
div[data-testid="stButton"] > button[kind="primary"]:hover {{
    border-color: {TEAL}; background: linear-gradient(105deg, #20BDA7, #169C90);
}}
@media (max-width: 700px) {{
    .block-container {{padding: 1.3rem 1rem 3rem;}}
    .pp-hero {{border-radius: 17px;}}
    div[data-testid="stMetric"] {{min-height: 92px; padding: 13px;}}
}}
</style>
"""


def inject_css():
    st.markdown(CSS, unsafe_allow_html=True)


def badge(kind):
    cls = {"synthetic": "pp-syn", "uploaded": "pp-up", "unconstrained": "pp-unc", "anchored": "pp-anc"}.get(kind, "pp-up")
    label = {"synthetic": "SYNTHETIC DATA", "uploaded": "USER DATA", "unconstrained": "UNCONSTRAINED DISCOVERY",
             "anchored": "ANCHORED · IMPOSED STRUCTURE"}.get(kind, kind.upper())
    return f'<span class="pp-badge {cls}">{label}</span>'


def pretty_latex(s):
    """sympy latex -> nicer symbols (vx -> v_x, x0 -> x_0 ...)."""
    s = re.sub(r"\bvx\b", r"v_{x}", s)
    s = re.sub(r"\bvy\b", r"v_{y}", s)
    return s


def get_lib():
    if "lib" not in st.session_state:
        st.session_state["lib"] = Library(WORKSPACE)
    return st.session_state["lib"]


def goto(page):
    st.session_state["nav"] = page


def page_header(title, sub=None):
    subtitle = f'<p class="pp-page-subtitle">{sub}</p>' if sub else ""
    st.markdown(
        f'<div class="pp-page-header"><div class="pp-page-eyebrow">From Pixels to Principles · Workspace</div>'
        f'<div class="pp-page-title">{title}</div>{subtitle}</div>',
        unsafe_allow_html=True,
    )


def exp_label(m):
    return f'{m["id"]} · {m.get("kind", "?")} · {"synthetic" if m.get("source") == "synthetic" else "user"}'


def load_tracks(lib, ids):
    return {i: lib.load_track(i) for i in ids}


@st.cache_resource(show_spinner=False)
def gp_status():
    """(ok, message). Imports gplearn AND fits a tiny model, because gplearn 0.4.x can import fine yet crash
    at fit() under scikit-learn >= 1.6 (``_validate_data`` was removed) - a failure users would otherwise
    only meet half-way through a discovery run."""
    try:
        import numpy as np
        from gplearn.genetic import SymbolicRegressor
    except ImportError:
        return False, "The `gplearn` package is not installed. Run `pip install -r requirements.txt` and restart the app."
    try:
        X = np.linspace(0, 1, 20).reshape(-1, 1)
        SymbolicRegressor(population_size=20, generations=1, random_state=0).fit(X, X[:, 0] ** 2)
        return True, "ok"
    except Exception as e:                                           # noqa: BLE001 - report, do not crash
        return False, (f"gplearn is installed but failed a self-test ({type(e).__name__}: {e}). This usually means an "
                       "incompatible scikit-learn; try `pip install 'scikit-learn<1.6'` and restart the app.")


def gp_available():
    return gp_status()[0]


def show_video(container, path, caption=None):
    """Display ``path`` in ``container`` (st or a column) as a browser-playable H.264 stream.

    Converted copies are cached under ``WORKSPACE/video_cache``. Never fails silently: a missing
    file or conversion error is reported with the file name and reason. Returns True if shown.
    """
    if not path:
        container.warning("No video is stored for this experiment (e.g. it was imported from a CSV).")
        return False
    try:
        with st.spinner("Preparing video …"):
            playable = _playable(str(path), str(WORKSPACE))
        container.video(playable.read_bytes(), format="video/mp4")
        if caption:
            container.caption(caption)
        return True
    except V.VideoError as e:
        container.error(f"Video cannot be played: {e}")
    except OSError as e:
        container.error(f"Video file could not be read: {path} ({e})")
    return False


@st.cache_data(show_spinner=False)
def _playable_cached(path, workspace, mtime):
    return str(V.playable_path(path, workspace))


def _playable(path, workspace):
    p = Path(path)
    mtime = p.stat().st_mtime if p.exists() else 0.0
    return Path(_playable_cached(path, workspace, mtime))
