import streamlit as st

from components.layout import configure_page, render_footer
from components.charts import rpm_by_pressure_chart, rpm_heatmap
from data.experimental_data import get_long_dataframe, get_wide_dataframe, LOADS_KG

configure_page("Results and analysis", "📈", "results_analysis")

st.title("Results & analysis")
df = get_long_dataframe()
wide = get_wide_dataframe()

choice = st.selectbox(
    "Show one load condition (or all)",
    ["All loads"] + [f"{value:g} kg" for value in LOADS_KG],
)
selected = None if choice == "All loads" else float(choice.replace(" kg", ""))

st.plotly_chart(rpm_by_pressure_chart(df, selected), use_container_width=True)
st.plotly_chart(rpm_heatmap(wide), use_container_width=True)

st.subheader("Key observations")
st.markdown(
    """
    - At every tabulated load, the recorded RPM increases as pressure increases (3 to 7 bar).
    - At every tabulated pressure, the recorded RPM decreases as applied load increases (0 to 2.5 kg).
    - The maximum RPM in the detailed table is 732 rpm at 7 bar and no load.
    - The minimum RPM in the detailed table is 472 rpm at 3 bar and 2.5 kg.
    """
)
st.info(
    "The paper describes an average reduction of about 26 rpm for each 0.5 kg "
    "load increase. Individual table-to-table differences vary; use the displayed "
    "readings for exact comparisons."
)

render_footer()
