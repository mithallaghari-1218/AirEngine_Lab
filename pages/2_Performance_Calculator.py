import streamlit as st

from components.layout import configure_page, render_footer
from data.experimental_data import PRESSURES_BAR, LOADS_KG, lookup_rpm
from calculations.engine_performance import (
    calculate_worked_example,
    calculate_torque_according_to_thesis,
    calculate_power_w,
)

configure_page("Performance calculator", "🧮", "performance_calculator")

st.title("Engine performance calculator")
st.caption(
    "Experimental RPM lookup plus a separate, transparent reproduction "
    "of the thesis worked calculation."
)

st.subheader("A. Experimental RPM lookup")
left, right = st.columns(2)

with left:
    pressure = st.selectbox(
        "Measured inlet pressure",
        PRESSURES_BAR,
        format_func=lambda value: f"{value} bar",
    )
    load = st.selectbox(
        "Measured applied load",
        LOADS_KG,
        format_func=lambda value: f"{value:g} kg",
    )
    rpm = lookup_rpm(pressure, load)

with right:
    st.markdown("#### Published experimental reading")
    st.metric("Engine speed", f"{rpm} rpm")
    st.write(f"Selected operating point: **{pressure} bar** at **{float(load):g} kg**.")
    st.caption(
        "This is a direct lookup from the paper's experimental tables. "
        "No interpolation is performed."
    )

st.divider()
st.subheader("B. Thesis torque and power calculation")
st.write(
    "The following inputs reproduce the worked example shown in the thesis. "
    "They are editable so the equation can be explored, but changing them does "
    "not create a new experimental measurement."
)

c1, c2, c3 = st.columns(3)
with c1:
    w1 = st.number_input("Dead load w₁ (kg)", min_value=0.0, value=2.5, step=0.1)
    w2 = st.number_input("Spring-balance load w₂ (kg)", min_value=0.0, value=0.5, step=0.1)
with c2:
    D = st.number_input("Wheel diameter D (m)", min_value=0.0, value=0.14, step=0.01, format="%.3f")
    d = st.number_input("Rope diameter d (m)", min_value=0.0, value=0.20, step=0.01, format="%.3f")
with c3:
    n = st.number_input("Shaft speed N (rpm)", min_value=0.0, value=623.0, step=1.0)

try:
    torque = calculate_torque_according_to_thesis(w1, w2, D, d)
    power = calculate_power_w(torque, n)

    x, y, z = st.columns(3)
    x.metric("Formula torque", f"{torque:.3f} N·m")
    y.metric("Formula power", f"{power:.2f} W")
    z.metric("Shaft speed", f"{n:.0f} rpm")

    st.latex(r"T = (w_1-w_2)\left(\frac{D+d}{2}\right)g")
    st.latex(r"P = T\left(\frac{2\pi N}{60}\right)")
except ValueError as exc:
    st.error(str(exc))

st.warning(
    "Method note: the thesis defines D as wheel diameter and d as rope diameter "
    "and prints the equation above. The rope diameter default (0.20 m) is reproduced "
    "exactly as printed in the thesis and should be verified against the apparatus. "
    "Confirm the dynamometer geometry and units before reusing this equation for "
    "another apparatus."
)

with st.expander("Compare the printed equation with the thesis-reported example", expanded=True):
    example = calculate_worked_example()
    r1, r2 = st.columns(2)
    r1.metric("Torque from printed equation", f"{example['torque_nm']:.3f} N·m")
    r1.caption("Thesis-reported torque: 3.32 N·m")
    r2.metric("Power from printed equation", f"{example['power_w']:.2f} W")
    r2.caption("Thesis-reported power: 217.24 W")
    power_pi_314 = calculate_power_w(example["torque_nm"], example["speed_rpm"], pi_value=3.14)
    st.info(
        f"The printed equation with the listed example inputs gives approximately "
        f"{example['torque_nm']:.3f} N·m and {example['power_w']:.2f} W "
        f"(using π = 3.14 instead: {power_pi_314:.2f} W). Neither exactly reproduces the "
        f"thesis-reported 3.32 N·m and 217.24 W. The source discrepancy is shown "
        f"transparently and has not been silently adjusted."
    )

render_footer()