"""Interactive Plotly Express and Graph Objects charts for SBP payment trends."""

from __future__ import annotations

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from src.config import COLORS


def _apply_base_layout(fig: go.Figure, title: str, subtitle: str = "") -> go.Figure:
    """Apply consistent dark navy styling, typography, and hover defaults to a chart."""
    full_title = (
        f"<b>{title}</b><br><span style='font-size:12px;color:{COLORS['text_muted']}'>{subtitle}</span>"
        if subtitle
        else f"<b>{title}</b>"
    )
    fig.update_layout(
        title=dict(
            text=full_title,
            x=0.02,
            xanchor="left",
            y=0.95,
            font=dict(size=16, color=COLORS["text_primary"], family="Inter, Segoe UI, sans-serif"),
        ),
        paper_bgcolor=COLORS["surface"],
        plot_bgcolor=COLORS["plot_bg"],
        font=dict(color=COLORS["text_secondary"], family="Inter, Segoe UI, sans-serif", size=12),
        margin=dict(l=48, r=28, t=78, b=48),
        hoverlabel=dict(
            bgcolor=COLORS["bg_secondary"],
            bordercolor=COLORS["teal"],
            font=dict(color=COLORS["text_primary"], size=12, family="Inter, Segoe UI, sans-serif"),
        ),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.01,
            xanchor="right",
            x=1.0,
            bgcolor="rgba(0,0,0,0)",
            font=dict(color=COLORS["text_secondary"], size=11),
        ),
        height=390,
    )
    fig.update_xaxes(
        showgrid=False,
        linecolor=COLORS["border"],
        tickfont=dict(color=COLORS["text_secondary"], size=12),
        title_font=dict(color=COLORS["text_muted"], size=12),
    )
    fig.update_yaxes(
        gridcolor=COLORS["grid"],
        zeroline=False,
        linecolor=COLORS["border"],
        tickfont=dict(color=COLORS["text_secondary"], size=12),
        title_font=dict(color=COLORS["text_muted"], size=12),
    )
    return fig


def build_transaction_volume_chart(df: pd.DataFrame) -> go.Figure:
    """1. Bar chart showing retail payment transaction volume growth (Plotly Express)."""
    plot_df = df.sort_values("Year Order").copy()
    plot_df["Label"] = plot_df["Retail Payment Transactions (Billions)"].map(
        lambda v: f"{v:.1f}B"
    )
    plot_df["YoY Display"] = plot_df["YoY Transaction Growth (%)"].map(
        lambda v: "Base Year" if pd.isna(v) else f"+{v:.1f}% YoY"
    )

    color_map = {
        "FY2022–23": COLORS["blue"],
        "FY2023–24": COLORS["cyan"],
        "FY2024–25": COLORS["teal"],
    }

    fig = px.bar(
        plot_df,
        x="Financial Year",
        y="Retail Payment Transactions (Billions)",
        text="Label",
        color="Financial Year",
        color_discrete_map=color_map,
        custom_data=["Digital Payment Share (%)", "YoY Display"],
    )

    fig.update_traces(
        textposition="outside",
        textfont=dict(color=COLORS["text_primary"], size=13, family="Inter, Segoe UI, sans-serif"),
        width=0.48,
        marker_line_color="rgba(248, 250, 252, 0.18)",
        marker_line_width=1,
        hovertemplate=(
            "<b>%{x}</b><br>"
            "Retail Transactions: <b>%{y:.1f} Billion</b><br>"
            "Digital Payment Share: %{customdata[0]:.0f}%<br>"
            "Annual Growth: %{customdata[1]}"
            "<extra></extra>"
        ),
    )

    max_val = float(plot_df["Retail Payment Transactions (Billions)"].max())
    fig.update_layout(showlegend=False)
    fig.update_yaxes(
        title_text="Retail Payment Transactions (Billions)",
        range=[0, max_val * 1.22],
    )
    fig.update_xaxes(title_text="Financial Year")
    return _apply_base_layout(
        fig,
        "Retail Payment Transaction Volume Growth",
        "Overall SBP retail payment transactions (billions)",
    )


def build_digital_share_line_chart(df: pd.DataFrame) -> go.Figure:
    """2. Line chart showing digital payment share across financial years (Plotly GO)."""
    plot_df = df.sort_values("Year Order").copy()
    plot_df["Label"] = plot_df["Digital Payment Share (%)"].map(lambda v: f"{v:.0f}%")
    plot_df["Cumulative Display"] = plot_df["Cumulative Share Increase (pp)"].map(
        lambda v: f"+{v:.0f} pp vs. FY2022–23" if v > 0 else "Baseline (0 pp)"
    )

    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=plot_df["Financial Year"],
            y=plot_df["Digital Payment Share (%)"],
            mode="lines+markers+text",
            name="Digital Payment Share",
            text=plot_df["Label"],
            textposition="top center",
            textfont=dict(color=COLORS["text_primary"], size=13),
            line=dict(color=COLORS["cyan"], width=3.5),
            marker=dict(
                color=COLORS["teal"],
                size=11,
                line=dict(color=COLORS["text_primary"], width=2),
            ),
            fill="tozeroy",
            fillcolor="rgba(6, 182, 212, 0.10)",
            customdata=plot_df[
                [
                    "Non-Digital Share (%)",
                    "Retail Payment Transactions (Billions)",
                    "Cumulative Display",
                ]
            ],
            hovertemplate=(
                "<b>%{x}</b><br>"
                "Digital Share: <b>%{y:.0f}%</b><br>"
                "Non-Digital Share: %{customdata[0]:.0f}%<br>"
                "Total Transactions: %{customdata[1]:.1f}B<br>"
                "Cumulative Shift: %{customdata[2]}"
                "<extra></extra>"
            ),
        )
    )

    fig.update_layout(showlegend=False)
    fig.update_yaxes(
        title_text="Digital Payment Share (%)",
        range=[0, 108],
        ticksuffix="%",
    )
    fig.update_xaxes(title_text="Financial Year")
    return _apply_base_layout(
        fig,
        "Digital Payment Share Across Financial Years",
        "Share of total SBP retail payment transactions conducted digitally",
    )


def build_yoy_growth_chart(df: pd.DataFrame) -> go.Figure:
    """3. Year-over-year transaction growth percentage chart (Plotly Express)."""
    plot_df = df.sort_values("Year Order").dropna(
        subset=["YoY Transaction Growth (%)"]
    ).copy()

    fig = go.Figure()
    if plot_df.empty:
        fig.add_annotation(
            text="Select FY2023–24 or FY2024–25 to display year-over-year growth rates.",
            xref="paper",
            yref="paper",
            x=0.5,
            y=0.5,
            showarrow=False,
            font=dict(color=COLORS["text_muted"], size=13),
        )
        fig.update_xaxes(title_text="Financial Year", visible=False)
        fig.update_yaxes(title_text="YoY Transaction Growth (%)", visible=False)
        return _apply_base_layout(
            fig,
            "Year-over-Year Transaction Growth (%)",
            "Comparison requires post-baseline financial years",
        )

    plot_df["Growth Label"] = plot_df["YoY Transaction Growth (%)"].map(
        lambda v: f"+{v:.1f}%"
    )
    plot_df["Volume Delta"] = plot_df["YoY Transaction Change (Billions)"].map(
        lambda v: f"+{v:.1f}B"
    )

    fig = px.bar(
        plot_df,
        x="Financial Year",
        y="YoY Transaction Growth (%)",
        text="Growth Label",
        color="Financial Year",
        color_discrete_map={
            "FY2023–24": COLORS["sky"],
            "FY2024–25": COLORS["teal"],
        },
        custom_data=[
            "Previous Transactions (Billions)",
            "Retail Payment Transactions (Billions)",
            "Volume Delta",
        ],
    )

    fig.update_traces(
        textposition="outside",
        textfont=dict(color=COLORS["text_primary"], size=13),
        width=0.42,
        marker_line_color="rgba(248, 250, 252, 0.18)",
        marker_line_width=1,
        hovertemplate=(
            "<b>%{x}</b><br>"
            "YoY Growth Rate: <b>+%{y:.1f}%</b><br>"
            "Volume Increase: %{customdata[2]}<br>"
            "Prior Year: %{customdata[0]:.1f}B → Current: %{customdata[1]:.1f}B"
            "<extra></extra>"
        ),
    )

    max_growth = float(plot_df["YoY Transaction Growth (%)"].max())
    fig.update_layout(showlegend=False)
    fig.update_yaxes(
        title_text="YoY Transaction Growth (%)",
        range=[0, max_growth * 1.25],
        ticksuffix="%",
    )
    fig.update_xaxes(title_text="Financial Year")
    return _apply_base_layout(
        fig,
        "Year-over-Year Transaction Growth Rate (%)",
        "Annual percentage expansion (Base Period: FY2022–23 = 4.7B)",
    )


def build_share_increase_comparison_chart(df: pd.DataFrame) -> go.Figure:
    """4. Digital payment share increase comparison (YoY vs. cumulative pp gain)."""
    plot_df = df.sort_values("Year Order").dropna(
        subset=["YoY Share Increase (pp)"]
    ).copy()

    if plot_df.empty:
        fig = go.Figure()
        fig.add_annotation(
            text="Select FY2023–24 or FY2024–25 to compare digital share gains.",
            xref="paper",
            yref="paper",
            x=0.5,
            y=0.5,
            showarrow=False,
            font=dict(color=COLORS["text_muted"], size=13),
        )
        fig.update_xaxes(visible=False)
        fig.update_yaxes(visible=False)
        return _apply_base_layout(
            fig,
            "Digital Payment Share Increase Comparison",
            "Percentage-point (pp) expansion relative to prior year & FY2022–23",
        )

    fig = go.Figure()
    fig.add_trace(
        go.Bar(
            name="Annual Increase (pp)",
            x=plot_df["Financial Year"],
            y=plot_df["YoY Share Increase (pp)"],
            text=plot_df["YoY Share Increase (pp)"].map(lambda v: f"+{v:.0f} pp"),
            textposition="outside",
            textfont=dict(color=COLORS["text_primary"], size=12),
            marker_color=COLORS["blue"],
            customdata=plot_df[["Digital Payment Share (%)", "Non-Digital Share (%)"]],
            hovertemplate=(
                "<b>%{x} — Annual Gain</b><br>"
                "YoY Share Gain: <b>+%{y:.0f} percentage points</b><br>"
                "Digital Share: %{customdata[0]:.0f}%<br>"
                "Non-Digital Share: %{customdata[1]:.0f}%"
                "<extra></extra>"
            ),
        )
    )
    fig.add_trace(
        go.Bar(
            name="Cumulative Gain vs. FY2022–23 (pp)",
            x=plot_df["Financial Year"],
            y=plot_df["Cumulative Share Increase (pp)"],
            text=plot_df["Cumulative Share Increase (pp)"].map(lambda v: f"+{v:.0f} pp"),
            textposition="outside",
            textfont=dict(color=COLORS["text_primary"], size=12),
            marker_color=COLORS["teal"],
            customdata=plot_df[["Digital Payment Share (%)", "Non-Digital Share (%)"]],
            hovertemplate=(
                "<b>%{x} — Cumulative Gain</b><br>"
                "Cumulative Gain vs. FY2022–23: <b>+%{y:.0f} percentage points</b><br>"
                "Digital Share: %{customdata[0]:.0f}%<br>"
                "Non-Digital Share: %{customdata[1]:.0f}%"
                "<extra></extra>"
            ),
        )
    )

    max_pp = float(plot_df["Cumulative Share Increase (pp)"].max())
    fig.update_layout(barmode="group", bargap=0.28, bargroupgap=0.14)
    fig.update_yaxes(
        title_text="Increase in Digital Share (Percentage Points)",
        range=[0, max_pp * 1.32],
    )
    fig.update_xaxes(title_text="Financial Year")
    return _apply_base_layout(
        fig,
        "Digital Payment Share Increase Comparison",
        "Annual vs. cumulative percentage-point (pp) expansion from FY2022–23 (76%)",
    )
