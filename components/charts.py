import plotly.express as px
import plotly.graph_objects as go

CHART_TEMPLATE = "plotly_white"
INK = "#14263A"
TEAL = "#0E7C86"
# Six clearly distinguishable colours (one per load condition).
LOAD_COLORS = ["#0E7C86", "#E07A1F", "#3A5BA0", "#B8892B", "#7B4F9E", "#5C6B7A"]
FONT = dict(family="DM Sans, sans-serif", color=INK)


def _load_label(value):
    return f"{float(value):g} kg"


def rpm_by_pressure_chart(df, selected_load=None):
    """Line chart of the published RPM readings. Only measured points are drawn."""
    data = df.copy()
    data["Load"] = data["Load (kg)"].map(_load_label)
    pressures = sorted(data["Pressure (bar)"].unique())

    if selected_load is not None:
        data = data[data["Load (kg)"] == float(selected_load)]
        fig = px.line(
            data, x="Pressure (bar)", y="Speed (rpm)", markers=True,
            title=f"Engine speed vs pressure · {float(selected_load):g} kg load",
            template=CHART_TEMPLATE, color_discrete_sequence=[TEAL],
        )
    else:
        order = [_load_label(v) for v in sorted(df["Load (kg)"].unique())]
        fig = px.line(
            data, x="Pressure (bar)", y="Speed (rpm)", color="Load", markers=True,
            title="Engine speed vs pressure at each load",
            template=CHART_TEMPLATE, color_discrete_sequence=LOAD_COLORS,
            category_orders={"Load": order},
        )

    fig.update_traces(marker=dict(size=8), line=dict(width=2.5))
    fig.update_xaxes(
        tickmode="array", tickvals=pressures,
        ticktext=[str(p) for p in pressures], title="Pressure (bar)",
    )
    fig.update_yaxes(title="Engine speed (rpm)")
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        legend_title_text="Applied load", font=FONT,
        margin=dict(l=10, r=10, t=55, b=10),
    )
    return fig


def rpm_heatmap(wide_df):
    """Heatmap of the published RPM readings with the value printed in every cell."""
    z = wide_df.drop(columns=["Pressure (bar)"]).to_numpy()
    x = list(wide_df.columns[1:])
    y = [f"{p} bar" for p in wide_df["Pressure (bar)"].tolist()]
    fig = go.Figure(
        data=go.Heatmap(
            z=z, x=x, y=y,
            colorscale=[[0.0, "#E8F4F5"], [0.5, "#5FB3B9"], [1.0, "#0A5E66"]],
            colorbar=dict(title="RPM"),
            texttemplate="%{z}",
            hovertemplate="%{y}, %{x}<br>%{z} rpm<extra></extra>",
            xgap=2, ygap=2,
        )
    )
    fig.update_xaxes(type="category", title="Applied load")
    fig.update_yaxes(type="category", categoryorder="array", categoryarray=y,
                     title="Pressure")
    fig.update_layout(
        title="Measured RPM across pressure and load",
        template=CHART_TEMPLATE, font=FONT,
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=10, t=55, b=10),
    )
    return fig
