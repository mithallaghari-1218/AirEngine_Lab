import streamlit as st

from components.layout import configure_page, render_footer

configure_page("Engine methodology", "⚙️", "engine_methodology")

st.title("Engine methodology")
st.caption(
    "Descriptions below are based on the undergraduate project thesis and published paper."
)

st.subheader("Base engine specifications")
specs = [
    ("Engine model", "Honda GX120UT1QX2 (118 cc generator engine)"),
    ("Engine type (thesis description)", "Air-cooled 4-stroke OHV"),
    ("Bore × stroke", "60 × 42 mm"),
    ("Displacement", "118 cm³"),
    ("PTO shaft rotation", "Counter-clockwise (viewed from PTO shaft side)"),
    ("Lubrication", "Splash"),
    ("Frame material", "Mild-steel rectangular bar, 25.4 × 50.8 mm"),
]
st.table(
    {
        "Specification": [item[0] for item in specs],
        "Source value": [item[1] for item in specs],
    }
)

st.subheader("Solenoid valve specifications (thesis Table 3.2)")
valve = [
    ("Model (as printed)", "FESTO VOFD-lt-m32-mn-g14-f10"),
    ("Valve function", "3/2, normally closed"),
    ("Flow rate", "450 l/min"),
    ("Operating pressure", "0–10 bar"),
    ("Power consumption", "3.5 W"),
    ("Operating voltage", "24 V ac/dc"),
]
st.table(
    {
        "Specification": [item[0] for item in valve],
        "Source value": [item[1] for item in valve],
    }
)

st.subheader("Mechanical modifications")
st.markdown(
    """
    - Petrol valve mechanism removed.
    - Inlet valve closed/sealed as described in the thesis.
    - Spark plug removed from the cylinder head.
    - Compressed-air inlet provided at the spark-plug position using a suitable connector.
    - Exhaust arrangement retained as described in the thesis.
    - A timing disc was prepared from a grinding disc and shaped according to piston position.
    """
)

st.subheader("Valve actuation system")
st.write(
    "The thesis describes a 3/2 normally closed solenoid valve, an Arduino Uno, "
    "an infrared sensor pair, a transistor, resistors, batteries and connecting wires. "
    "The timing disc interrupts the IR beam to control the solenoid valve."
)

st.subheader("Testing")
st.write(
    "Engine speed was measured using a tachometer. Torque and power testing used "
    "a dynamometer apparatus. The detailed RPM dataset reproduced in this portal "
    "is from the published paper."
)

st.warning(
    "The thesis and paper do not provide a complete dimensioned CAD drawing or all "
    "lever/apparatus dimensions in the extracted text. This portal therefore documents "
    "known specifications and does not invent missing geometry."
)

render_footer()
