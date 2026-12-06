"""Supabase client helper. Credentials come from Streamlit secrets or environment variables only."""

import logging
import os

import streamlit as st

logger = logging.getLogger(__name__)


def _read_setting(name):
    """Read a setting from st.secrets first, then from environment variables."""
    try:
        value = st.secrets.get(name, "")
    except Exception:
        value = ""
    return value or os.environ.get(name, "")


@st.cache_resource(show_spinner=False)
def _create_client(url, key):
    # Raising here is intentional: Streamlit does not cache exceptions,
    # so a failed connection is retried instead of being remembered forever.
    from supabase import create_client

    return create_client(url, key)


def get_supabase_client():
    """Return a cached Supabase client, or None when not configured or unreachable."""
    url = _read_setting("SUPABASE_URL")
    key = _read_setting("SUPABASE_ANON_KEY") or _read_setting("SUPABASE_PUBLISHABLE_KEY")
    if not url or not key:
        return None
    try:
        return _create_client(url, key)
    except Exception as exc:
        logger.warning("Supabase client could not be created: %s", exc)
        return None
