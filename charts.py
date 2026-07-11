"""Plotly figures, styled to the same tokens as the HTML.

Monochrome by default: ink markers, a dashed parity reference, horizontal grid
only. Distance above the parity line is the blind spot — that is the whole chart.
"""

import plotly.graph_objects as go
import pandas as pd

import theme

AXIS = dict(
    showgrid=False,
    zeroline=False,
    linecolor=theme.BORDER_VISIBLE,
    linewidth=1,
    ticks="outside",
    ticklen=4,
    tickcolor=theme.BORDER_VISIBLE,
    tickfont=dict(family="Space Mono, monospace", size=11, color=theme.INK_SECONDARY),
    title_font=dict(
        family="Space Mono, monospace", size=11, color=theme.INK_SECONDARY
    ),
)


def blind_spot_scatter(frame: pd.DataFrame, label: set[str]) -> go.Figure:
    """`label` names the points worth annotating. The rest cluster too tightly
    against the left axis to caption without collisions — they keep their hover."""
    limit = int(frame["Total downstream"].max()) + 12

    figure = go.Figure()
    figure.add_trace(
        go.Scatter(
            x=[0, limit],
            y=[0, limit],
            mode="lines",
            line=dict(color=theme.INK_DISABLED, width=1, dash="dash"),
            hoverinfo="skip",
        )
    )
    # Sits on the parity line, inside the x window. The line looks shallow because
    # the axes are scaled independently — angle is set to match, not to y = x.
    figure.add_annotation(
        x=34,
        y=34,
        text="NO HIDDEN REACH",
        showarrow=False,
        yshift=-11,
        textangle=-13,
        font=dict(family="Space Mono, monospace", size=10, color=theme.INK_DISABLED),
    )
    figure.add_trace(
        go.Scatter(
            x=frame["Direct"],
            y=frame["Total downstream"],
            mode="markers+text",
            text=[name if name in label else "" for name in frame["Package"]],
            textposition=[
                "middle left" if name == "tslib" else "middle right"
                for name in frame["Package"]
            ],
            textfont=dict(
                family="Space Mono, monospace", size=11, color=theme.INK_PRIMARY
            ),
            marker=dict(
                size=frame["Hidden"],
                sizemode="area",
                sizeref=frame["Hidden"].max() / 17**2,
                sizemin=5,
                color=theme.INK,
                line=dict(color=theme.PAPER, width=1),
            ),
            customdata=frame[["Package version", "Hidden", "Indirect %"]],
            hovertemplate=(
                "<b>%{customdata[0]}</b><br>direct %{x} · total %{y}<br>"
                "hidden %{customdata[1]} · %{customdata[2]:.2f}%% indirect"
                "<extra></extra>"
            ),
        )
    )

    figure.update_layout(
        showlegend=False,
        height=520,
        margin=dict(l=8, r=8, t=8, b=8),
        paper_bgcolor=theme.PAPER,
        plot_bgcolor=theme.PAPER,
        hoverlabel=dict(
            bgcolor=theme.SURFACE,
            bordercolor=theme.BORDER_VISIBLE,
            font=dict(family="Space Mono, monospace", size=12, color=theme.INK_PRIMARY),
        ),
        xaxis=dict(AXIS, title="VISIBLE DIRECT DEPENDENTS", range=[-1, 48]),
        yaxis=dict(
            AXIS,
            title="TOTAL DOWNSTREAM NODES",
            range=[0, limit],
            showgrid=True,
            gridcolor=theme.BORDER,
            gridwidth=1,
        ),
    )
    return figure
