import streamlit as st

from components.layout import configure_page, render_footer

configure_page("Research overview", "📘", "research_overview")

st.title("Research overview")
st.write(
    "This portal presents the experimental investigation of an engine modified "
    "to operate using compressed air."
)

st.subheader("Research purpose")
st.write(
    "The journal paper discusses the modification of a single-cylinder Honda engine "
    "and testing its speed under different compressed-air pressures and applied loads."
)

st.subheader("Working principle")
st.write(
    "Compressed air is admitted to the cylinder through an inlet arrangement. "
    "Expansion of the compressed air displaces the piston and provides useful work "
    "to the crankshaft. The research describes a valve actuation system using an "
    "Arduino Uno, an infrared pair and a 3/2 solenoid valve."
)

st.subheader("Reported operating observations")
c1, c2, c3 = st.columns(3)
c1.metric("Pressure range in dataset", "3–7 bar")
c2.metric("Load range", "0–2.5 kg")
c3.metric("No-load speed range", "616–732 rpm")

st.info(
    "The paper abstract also mentions a broader operating pressure range of 2–10 bar "
    "and a no-load speed range of 600–800 rpm. The detailed tabulated dataset "
    "reproduced here covers 3–7 bar. The paper conclusion also states 3–7 bar, "
    "whereas the thesis conclusion states 3–8 bar; both wordings are reported as written."
)

st.subheader("Source distinction")
st.write(
    "The published paper title uses the wording “Two-Stroke Engine”. The thesis "
    "title is “Design and Fabrication of Air Driven Engine” and its component "
    "chapter describes a four-stroke OHV donor engine. Both source descriptions "
    "are retained as written."
)

render_footer()
