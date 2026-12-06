import streamlit as st

from components.layout import configure_page, render_footer
from config import APP_NAME
from services.visitor_analytics import get_analytics_summary

configure_page("About", "ℹ️", "about")

st.title(f"About {APP_NAME}")
st.write(
    "AirEngine Lab is an educational and academic web application built to make "
    "the experimental findings of an air-driven engine easier to explore."
)

st.subheader("Scope")
st.write(
    "The portal provides source-based experimental data lookup, visual comparisons, "
    "a transparent reproduction of a thesis calculation, and a summary of the "
    "engineering methodology."
)

st.subheader("What this portal does not claim")
st.markdown(
    """
    - It is not a new experimental test campaign.
    - It is not a validated thermodynamic or CFD simulation.
    - It is not a full dimensioned CAD model.
    - It does not infer unmeasured RPM values.
    - It does not treat one reported torque/power calculation as a measured result for every operating point.
    - It does not claim that compressed air is energy-free: air must be compressed using an external energy source. The paper title's wording is reproduced as published.
    """
)

st.subheader("Visitor analytics")
summary = get_analytics_summary()
c1, c2, c3 = st.columns(3)
c1.metric("Tracked page loads", summary["total_page_loads"])
c2.metric("Unique sessions", summary["unique_sessions"])
c3.metric("Storage", summary["storage_status"])
st.caption(
    "Unique sessions are browser/app sessions, not verified unique people, and counts "
    "are approximate. Persistent analytics requires Supabase configuration."
)

render_footer()
