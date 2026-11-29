"""From Pixels to Principles - scientific discovery from video.   Run:  streamlit run app.py"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

import streamlit as st

st.set_page_config(page_title="From Pixels to Principles", page_icon="◉", layout="wide")

from ui import common, home, lab, motion, discovery_page, validation, library, methodology  # noqa: E402

PAGES = {
    "Home": home.render,
    "Experiment Lab": lab.render,
    "Motion Analysis": motion.render,
    "Equation Discovery": discovery_page.render,
    "Scientific Validation": validation.render,
    "Experiment Library": library.render,
    "Methodology": methodology.render,
}

common.inject_css()
st.session_state.setdefault("nav", "Home")
with st.sidebar:
    st.markdown(
        '<div class="pp-sidebar-brand">'
        '<div class="pp-brand-mark">P<span>·</span>P</div>'
        '<div><div class="pp-brand-overline">VIDEO · PHYSICS</div>'
        '<div class="pp-brand-name">Pixels to<br>Principles</div></div>'
        '</div>',
        unsafe_allow_html=True,
    )
    st.caption("An interactive motion-science workbench")
    st.markdown('<div class="pp-nav-label">WORKSPACE</div>', unsafe_allow_html=True)
    st.radio("Navigate", list(PAGES), key="nav", label_visibility="collapsed")
    st.divider()
    lib = common.get_lib()
    st.markdown('<div class="pp-nav-label">YOUR SESSION</div>', unsafe_allow_html=True)
    st.caption(f"{len(lib.list_experiments())} experiments · {len(lib.list_runs())} discovery runs")
    if st.session_state.get("current"):
        st.caption("An unsaved Lab result is in memory")
    st.caption("App workspace")

try:
    PAGES[st.session_state["nav"]]()
except Exception as exc:                                    # noqa: BLE001 - last-resort guard, keep the app alive
    st.error(f"Unexpected error: {type(exc).__name__}: {exc}")
    st.exception(exc)
