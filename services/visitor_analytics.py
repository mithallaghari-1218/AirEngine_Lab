import logging
import uuid

import streamlit as st

from services.supabase_client import get_supabase_client

logger = logging.getLogger(__name__)

_WRITE_STATE_KEY = "_airengine_write_state"  # "ok" | "failed" | "no_client"


def _session_id():
    """Return a stable identifier for the current Streamlit browser session."""
    if "airengine_session_id" not in st.session_state:
        st.session_state.airengine_session_id = str(uuid.uuid4())
    return st.session_state.airengine_session_id


def record_visit(page_name="overview"):
    """
    Record entry into a different portal page.

    Streamlit reruns scripts after widget interactions. The last-page guard
    prevents those reruns from being counted as additional page visits.
    """
    last_page = st.session_state.get("_airengine_last_analytics_page")
    if last_page == page_name:
        return

    st.session_state["_airengine_last_analytics_page"] = page_name
    session_id = _session_id()
    client = get_supabase_client()

    if client is None:
        st.session_state[_WRITE_STATE_KEY] = "no_client"
    else:
        try:
            client.rpc("record_airengine_visit", {"p_session": session_id}).execute()
            st.session_state[_WRITE_STATE_KEY] = "ok"
            return
        except Exception as exc:
            logger.warning("Supabase visit write failed: %s", exc)
            st.session_state[_WRITE_STATE_KEY] = "failed"

    # Session-only fallback (resets when the browser session ends).
    st.session_state["_local_page_loads"] = st.session_state.get("_local_page_loads", 0) + 1
    st.session_state["_local_sessions"] = 1


@st.cache_data(ttl=10, show_spinner=False)
def _fetch_remote_summary(_client):
    """Read the aggregate counters (cached briefly; the client is not hashed)."""
    data = _client.rpc("get_airengine_analytics").execute().data
    if isinstance(data, list):
        row = data[0] if data else {}
    elif isinstance(data, dict):
        row = data
    else:
        row = {}
    return {
        "total_page_loads": int(row.get("total_page_loads", 0)),
        "unique_sessions": int(row.get("unique_sessions", 0)),
    }


def get_analytics_summary():
    """Return persistent Supabase analytics, or a clearly labelled local fallback."""
    write_state = st.session_state.get(_WRITE_STATE_KEY)
    client = get_supabase_client()

    if client is not None:
        try:
            summary = _fetch_remote_summary(client)
            if write_state == "failed":
                status = "Supabase reachable, saving failed"
            elif write_state == "ok":
                status = "Supabase persistent"
            else:
                status = "Supabase connected"
            return {**summary, "storage_status": status}
        except Exception as exc:
            logger.warning("Supabase analytics read failed: %s", exc)

    if write_state == "failed" or client is not None:
        status = "Supabase unavailable (session-only)"
    else:
        status = "Not configured (session-only)"

    return {
        "total_page_loads": int(st.session_state.get("_local_page_loads", 0)),
        "unique_sessions": int(st.session_state.get("_local_sessions", 0)),
        "storage_status": status,
    }
