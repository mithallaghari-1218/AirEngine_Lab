import streamlit as st

from components.layout import configure_page, render_footer
from data.experimental_data import get_long_dataframe, get_wide_dataframe

configure_page("Experimental dataset", "📊", "experimental_data")

st.title("Experimental dataset")
st.write(
    "RPM values transcribed from Tables 2–7 of the published QUEST Research Journal paper."
)

wide = get_wide_dataframe()
long = get_long_dataframe()

st.subheader("Complete pressure–load matrix")
st.dataframe(wide, use_container_width=True, hide_index=True)
st.download_button(
    "Download experimental data (CSV)",
    long.to_csv(index=False).encode("utf-8"),
    "airengine_experimental_rpm.csv",
    "text/csv",
)

st.subheader("Long-format records")
st.dataframe(long, use_container_width=True, hide_index=True)
st.caption(
    "Source: QUEST Research Journal, Vol. 17, No. 2 (2019), pp. 40–41, Tables 2–7. "
    "Values are presented as printed; no interpolation or smoothing is applied."
)

render_footer()
