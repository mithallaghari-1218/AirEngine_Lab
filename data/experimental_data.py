"""Experimental RPM readings transcribed from Tables 2–7 of the 2019 paper."""

import pandas as pd

PRESSURES_BAR = [3, 4, 5, 6, 7]
LOADS_KG = [0.0, 0.5, 1.0, 1.5, 2.0, 2.5]

# Rows are pressure in bar; columns are applied load in kg.
RPM_MATRIX = {
    3: [616, 590, 572, 541, 534, 472],
    4: [670, 636, 626, 586, 571, 518],
    5: [688, 651, 640, 616, 600, 550],
    6: [700, 675, 647, 626, 617, 587],
    7: [732, 703, 672, 656, 647, 623],
}

def get_long_dataframe() -> pd.DataFrame:
    records = []
    for pressure, readings in RPM_MATRIX.items():
        for load, rpm in zip(LOADS_KG, readings):
            records.append({
                "Pressure (bar)": pressure,
                "Load (kg)": load,
                "Speed (rpm)": rpm,
                "Data type": "Published experimental reading",
            })
    return pd.DataFrame(records)

def get_wide_dataframe() -> pd.DataFrame:
    df = pd.DataFrame.from_dict(RPM_MATRIX, orient="index", columns=LOADS_KG)
    df.index.name = "Pressure (bar)"
    df.columns = [f"{load:g} kg" for load in df.columns]
    return df.reset_index()

def lookup_rpm(pressure_bar: int, load_kg: float) -> int:
    if pressure_bar not in RPM_MATRIX:
        raise ValueError("Pressure must be one of the measured values: 3, 4, 5, 6 or 7 bar.")
    if load_kg not in LOADS_KG:
        raise ValueError("Load must be one of the measured values: 0, 0.5, 1, 1.5, 2 or 2.5 kg.")
    index = LOADS_KG.index(float(load_kg))
    return RPM_MATRIX[int(pressure_bar)][index]
