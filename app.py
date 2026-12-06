import streamlit as st

from components.layout import configure_page, render_footer
from services.visitor_analytics import get_analytics_summary


configure_page("Overview", "⚙️", "overview")
analytics = get_analytics_summary()

st.markdown(
    """
    <section class="hero">
      <div class="eyebrow">MECHANICAL ENGINEERING • RESEARCH • DATA</div>
      <div class="hero-title">Explore the science<br><span>behind air power.</span></div>
      <p>A research-led interactive portal documenting an experimental air-driven
      engine, its measured performance, and the calculations behind the results.</p>
      <div class="hero-note">Built from the published QUEST Research Journal paper and the
      associated undergraduate project thesis.</div>
    </section>
    """,
    unsafe_allow_html=True,
)

st.markdown("### Research at a glance")
cols = st.columns(4)
metrics = [
    ("5", "", "Test pressures", "3–7 bar"),
    ("6", "", "Load conditions", "0–2.5 kg"),
    ("3.32", "N·m", "Reported torque", "Thesis worked example"),
    ("217.24", "W", "Reported power", "Thesis worked example"),
]
for col, (value, unit, label, note) in zip(cols, metrics):
    unit_html = f'<span class="metric-unit">{unit}</span>' if unit else ""
    with col:
        st.markdown(
            f'<div class="metric-card"><div class="metric-value">{value}{unit_html}</div>'
            f'<div class="metric-label">{label}</div><div class="metric-note">{note}</div></div>',
            unsafe_allow_html=True,
        )

st.markdown("### Explore the research")
cards = [
    ("01", "Performance calculator", "Select a measured pressure and load to retrieve its recorded RPM and explore the thesis calculation method."),
    ("02", "Experimental dataset", "Inspect the complete pressure, load and RPM matrix transcribed from the research paper."),
    ("03", "Results & analysis", "Compare measured operating conditions through interactive charts and tables."),
    ("04", "Engine methodology", "Review the engine configuration, modifications, valve actuation and testing approach."),
]
grid = st.columns(2)
for index, (number, title, description) in enumerate(cards):
    with grid[index % 2]:
        st.markdown(
            f'<div class="feature-card"><div class="feature-number">{number}</div>'
            f'<h3>{title}</h3><p>{description}</p></div>',
            unsafe_allow_html=True,
        )

st.markdown("### About this research")
st.write(
    "The experimental work investigates a modified single-cylinder Honda engine "
    "operating with compressed air. The journal paper reports measured engine speed "
    "at five pressure settings and six load conditions. The thesis provides additional "
    "project methodology, component descriptions and a worked dynamometer calculation."
)
st.info(
    "Research integrity note: measured RPM values are shown as transcribed from the "
    "paper. Torque and power are shown as the specific reported thesis calculation, "
    "not as independently measured values for every pressure/load combination."
)

st.markdown("### Portal activity")
a, b, c = st.columns(3)
a.metric("Tracked page loads", analytics["total_page_loads"])
b.metric("Unique sessions", analytics["unique_sessions"])
c.metric("Analytics storage", analytics["storage_status"])
st.caption(
    "A browser session is not a verified unique person, and counts are approximate. "
    "Analytics is persistent only when Supabase is configured and reachable."
)

render_footer()
