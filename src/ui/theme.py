"""Loads the stylesheet and draws shared UI components."""
from base64 import b64encode
from html import escape

import streamlit as st

from src.config import APP_NAME, APP_TAGLINE, ASSETS_DIR


def load_css() -> None:
    """Pick light or dark colours, then inject assets/style.css."""
    dark = st.context.theme.type == "dark"
    box, text, muted, line = (
        ("#1E1545", "#F1EDFF", "#B5ADD9", "#35296B") if dark
        else ("#FFFFFF", "#1F1147", "#6B6390", "#E6DCFF"))
    art = b64encode((ASSETS_DIR / "banner.svg").read_bytes()).decode()
    colours = (f":root{{--box:{box};--text:{text};--muted:{muted};--line:{line};"
               f"--art:url('data:image/svg+xml;base64,{art}');}}")
    css = (ASSETS_DIR / "style.css").read_text(encoding="utf-8")
    st.markdown(f"<style>{colours}{css}</style>", unsafe_allow_html=True)


def page_header() -> None:
    """Purple banner shown at the top of the app."""
    first, second = APP_NAME[:5], APP_NAME[5:]
    st.markdown(
        f'<div class="hero"><h1>{first}<b>{second}</b></h1><p>{APP_TAGLINE}</p></div>',
        unsafe_allow_html=True,
    )


def card(title: str, value: str, note: str = "") -> None:
    """A small information card."""
    st.markdown(
        f'<div class="card"><span>{escape(title)}</span>'
        f"<strong>{escape(value)}</strong><small>{escape(note)}</small></div>",
        unsafe_allow_html=True,
    )