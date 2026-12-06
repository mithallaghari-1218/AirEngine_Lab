import streamlit as st

from components.layout import configure_page, render_footer
from config import (
    PAPER_TITLE,
    PAPER_AUTHORS,
    JOURNAL,
    JOURNAL_DETAILS,
    THESIS_TITLE,
    THESIS_YEAR,
    THESIS_SUPERVISOR,
    UNIVERSITY,
    PAPER_URL,
    GOOGLE_SCHOLAR_URL,
)

configure_page("Publications", "📄", "publications")

st.title("Publications & academic record")
st.subheader("Published research paper")
st.markdown(f"**{PAPER_TITLE}**")
st.write(PAPER_AUTHORS)
st.write(f"*{JOURNAL}*, {JOURNAL_DETAILS}.")
st.caption(
    "ISSN: 2523-0379 (Online); ISSN: 1605-8607 (Print), as printed in the article."
)

if PAPER_URL:
    st.link_button("Open published paper", PAPER_URL)
else:
    st.info(
        "Publisher/article URL has not yet been added. Add only a verified permanent URL."
    )

st.divider()
st.subheader("Undergraduate project thesis")
st.markdown(f"**{THESIS_TITLE}**")
st.write(f"Department of Mechanical Engineering, {UNIVERSITY}.")
st.write(f"Thesis year: {THESIS_YEAR} · Supervisor: {THESIS_SUPERVISOR}")
st.write(
    "The thesis documents the engine components, fabrication methodology, valve "
    "actuation, testing apparatus, observations and worked torque/power calculation."
)

if GOOGLE_SCHOLAR_URL:
    st.link_button("Google Scholar profile", GOOGLE_SCHOLAR_URL)
else:
    st.caption(
        "Google Scholar profile link can be added in config.py after confirming "
        "the public profile URL."
    )

st.warning(
    "Bibliographic metadata is reproduced from the supplied article. DOI and "
    "publisher URL are intentionally omitted until verified."
)

render_footer()