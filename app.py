"""Main Streamlit application for the Pakistan E-Commerce & Digital Payment Dashboard."""

from __future__ import annotations

import html
import pandas as pd
import streamlit as st

from src.charts import (
    build_digital_share_line_chart,
    build_share_increase_comparison_chart,
    build_transaction_volume_chart,
    build_yoy_growth_chart,
)
from src.config import (
    DASHBOARD_SUBTITLE,
    DASHBOARD_TITLE,
    DATA_PATH,
    FOOTER_TEXT,
    NAV_SECTIONS,
    REPORT_TITLE,
    SCOPE_DISCLOSURE,
)
from src.content import (
    DATA_SOURCE_NOTES,
    LOYALTY_FACTORS,
    METHODOLOGY_NOTES,
    RECOMMENDATIONS,
)
from src.data_loader import (
    DatasetValidationError,
    compute_kpi_metrics,
    load_and_validate_payment_data,
)
from src.styles import get_custom_css


st.set_page_config(
    page_title=DASHBOARD_TITLE,
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)


@st.cache_data(show_spinner=False)
def get_validated_dataset() -> pd.DataFrame:
    """Load and cache the validated SBP retail payment dataset."""
    return load_and_validate_payment_data(DATA_PATH)


def render_header() -> None:
    """Render the dashboard title, subtitle, research report citation, and scope notice."""
    st.markdown(
        f"""
        <div class="hero-header">
            <div class="report-kicker">Business Writing Research Dashboard · Pakistan E-Commerce Analysis</div>
            <h1 class="dashboard-title">{html.escape(DASHBOARD_TITLE)}</h1>
            <p class="dashboard-subtitle">{html.escape(DASHBOARD_SUBTITLE)}</p>
            <p class="report-citation"><strong>Research Report:</strong> “{html.escape(REPORT_TITLE)}”</p>
        </div>
        <div class="scope-banner">
            <strong>Data Scope &amp; Attribution:</strong> {html.escape(SCOPE_DISCLOSURE.replace("Analytical Scope Disclosure: ", ""))}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_sidebar(full_df: pd.DataFrame) -> tuple[str, list[str], bool]:
    """Render sidebar navigation, financial year filter, and CSV export."""
    with st.sidebar:
        st.markdown("### Dashboard Controls")
        selected_section = st.radio(
            "Navigate Section",
            options=NAV_SECTIONS,
            index=0,
            help="View the complete research report dashboard or focus on a specific section.",
        )

        st.markdown("---")
        all_years = full_df.sort_values("Year Order")["Financial Year"].tolist()
        selected_years = st.multiselect(
            "Filter Financial Years",
            options=all_years,
            default=all_years,
            help="Filter KPI calculations, charts, and the dataset table by SBP financial year.",
        )

        show_data_table = st.checkbox(
            "Show validated dataset table",
            value=True,
            help="Toggle the structured SBP dataset table under the KPI summary.",
        )

        st.markdown("---")
        csv_bytes = full_df[
            [
                "Financial Year",
                "Retail Payment Transactions (Billions)",
                "Digital Payment Share (%)",
            ]
        ].to_csv(index=False).encode("utf-8")
        st.download_button(
            label="Download Dataset (CSV)",
            data=csv_bytes,
            file_name="payment_trends.csv",
            mime="text/csv",
            width="stretch",
        )

        st.markdown(
            """
            <div class="sidebar-card">
                <strong>Scope Reminder</strong><br>
                SBP figures measure <em>overall retail payment infrastructure</em> across Pakistan,
                not direct e-commerce customer loyalty scores. Qualitative loyalty factors are
                synthesized without fabricated rankings or scores.
            </div>
            """,
            unsafe_allow_html=True,
        )

    return selected_section, selected_years, show_data_table


def render_kpi_section(
    filtered_df: pd.DataFrame, full_df: pd.DataFrame, show_data_table: bool
) -> None:
    """Render the four executive KPI cards and optional validated data table."""
    kpis = compute_kpi_metrics(filtered_df, full_df)
    if not kpis["has_data"]:
        st.warning("Select at least one financial year in the sidebar to display metrics.")
        return

    st.markdown(
        '<div class="section-heading">Executive Payment Indicators (SBP Retail Data)</div>'
        '<div class="section-caption">Macro retail payment indicators contextualizing digital payment readiness in Pakistan.</div>',
        unsafe_allow_html=True,
    )

    yoy_tx_note = (
        f"+{kpis['latest_yoy_growth']:.1f}% vs. prior year"
        if kpis["latest_yoy_growth"] is not None
        else "Base period in dataset"
    )
    yoy_share_note = (
        f"+{kpis['latest_yoy_share_pp']:.0f} pp vs. prior year"
        if kpis["latest_yoy_share_pp"] is not None
        else "Base period in dataset"
    )
    span_label = f"{kpis['growth_start_year']} to {kpis['growth_end_year']}"

    col1, col2, col3, col4 = st.columns(4, gap="medium")

    with col1:
        st.markdown(
            f"""
            <div class="kpi-card accent-teal">
                <div class="kpi-label">Latest Retail Payment Transactions</div>
                <div class="kpi-value">{kpis['latest_tx']:.1f} Billion</div>
                <div class="kpi-meta">{html.escape(kpis['latest_year'])} · {html.escape(yoy_tx_note)}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            f"""
            <div class="kpi-card accent-cyan">
                <div class="kpi-label">Latest Digital Payment Share</div>
                <div class="kpi-value">{kpis['latest_share']:.0f}%</div>
                <div class="kpi-meta">{html.escape(kpis['latest_year'])} · {html.escape(yoy_share_note)}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col3:
        st.markdown(
            f"""
            <div class="kpi-card accent-blue">
                <div class="kpi-label">Transaction Growth ({html.escape(kpis['growth_start_year'])} to {html.escape(kpis['growth_end_year'])})</div>
                <div class="kpi-value">+{kpis['tx_growth_pct']:.1f}%</div>
                <div class="kpi-meta">+{kpis['tx_diff_billions']:.1f}B volume ({html.escape(span_label)})</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col4:
        st.markdown(
            f"""
            <div class="kpi-card accent-sky">
                <div class="kpi-label">Digital Payment Share Increase</div>
                <div class="kpi-value">+{kpis['share_increase_pp']:.0f} pp</div>
                <div class="kpi-meta">Percentage points ({html.escape(span_label)})</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    if show_data_table:
        st.markdown("<div style='height: 1rem;'></div>", unsafe_allow_html=True)
        display_df = filtered_df.sort_values("Year Order")[
            [
                "Financial Year",
                "Retail Payment Transactions (Billions)",
                "Digital Payment Share (%)",
                "YoY Transaction Growth (%)",
                "YoY Share Increase (pp)",
            ]
        ].copy()
        display_df["YoY Transaction Growth (%)"] = display_df[
            "YoY Transaction Growth (%)"
        ].map(lambda v: "Base Year" if pd.isna(v) else f"+{v:.1f}%")
        display_df["YoY Share Increase (pp)"] = display_df[
            "YoY Share Increase (pp)"
        ].map(lambda v: "Base Year" if pd.isna(v) else f"+{v:.0f} pp")

        st.dataframe(
            display_df,
            width="stretch",
            hide_index=True,
            column_config={
                "Financial Year": st.column_config.TextColumn("Financial Year"),
                "Retail Payment Transactions (Billions)": st.column_config.NumberColumn(
                    "Retail Payment Transactions (Billions)", format="%.1f"
                ),
                "Digital Payment Share (%)": st.column_config.NumberColumn(
                    "Digital Payment Share (%)", format="%d%%"
                ),
                "YoY Transaction Growth (%)": st.column_config.TextColumn(
                    "YoY Transaction Growth"
                ),
                "YoY Share Increase (pp)": st.column_config.TextColumn(
                    "YoY Digital Share Change"
                ),
            },
        )


def render_charts_section(filtered_df: pd.DataFrame) -> None:
    """Render all four interactive Plotly visualisations in a balanced 2x2 grid."""
    if filtered_df.empty:
        return

    st.markdown(
        '<div class="section-heading">Digital Payment &amp; Transaction Growth Visualisations</div>'
        '<div class="section-caption">Interactive SBP retail payment series. Hover over data points for exact figures, or filter financial years in the sidebar.</div>',
        unsafe_allow_html=True,
    )

    chart_config = {"displayModeBar": "hover", "responsive": True}

    row1_col1, row1_col2 = st.columns(2, gap="medium")
    with row1_col1:
        st.plotly_chart(
            build_transaction_volume_chart(filtered_df),
            width="stretch",
            config=chart_config,
        )
    with row1_col2:
        st.plotly_chart(
            build_digital_share_line_chart(filtered_df),
            width="stretch",
            config=chart_config,
        )

    row2_col1, row2_col2 = st.columns(2, gap="medium")
    with row2_col1:
        st.plotly_chart(
            build_yoy_growth_chart(filtered_df),
            width="stretch",
            config=chart_config,
        )
    with row2_col2:
        st.plotly_chart(
            build_share_increase_comparison_chart(filtered_df),
            width="stretch",
            config=chart_config,
        )


def render_loyalty_analysis_section() -> None:
    """Render qualitative research synthesis for the five customer loyalty factors."""
    st.markdown(
        '<div class="section-heading">E-Commerce Customer Loyalty Factors in Pakistan</div>'
        '<div class="section-caption">Qualitative research findings explaining the drivers bridging customer satisfaction and long-term customer loyalty (no synthetic scores or rankings).</div>',
        unsafe_allow_html=True,
    )

    for factor in LOYALTY_FACTORS:
        st.markdown(
            f"""
            <div class="factor-card">
                <div class="factor-header">
                    <h3 class="factor-title">{html.escape(factor['title'])}</h3>
                    <span class="factor-badge">{html.escape(factor['pillar'])}</span>
                </div>
                <div class="factor-grid">
                    <div>
                        <div class="factor-sublabel">Explanation</div>
                        <p class="factor-text">{html.escape(factor['explanation'])}</p>
                    </div>
                    <div>
                        <div class="factor-sublabel">Business Importance</div>
                        <p class="factor-text">{html.escape(factor['business_importance'])}</p>
                    </div>
                    <div>
                        <div class="factor-sublabel">Practical Recommendation</div>
                        <p class="factor-text">{html.escape(factor['practical_recommendation'])}</p>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_recommendations_section() -> None:
    """Render the five actionable business recommendation insight cards."""
    st.markdown(
        '<div class="section-heading">Strategic Business Recommendations</div>'
        '<div class="section-caption">Actionable priorities for Pakistani e-commerce platforms converting digital payment growth into durable customer loyalty.</div>',
        unsafe_allow_html=True,
    )

    top_row = st.columns(3, gap="medium")
    for idx, rec in enumerate(RECOMMENDATIONS[:3]):
        with top_row[idx]:
            st.markdown(
                f"""
                <div class="rec-card">
                    <div class="rec-focus">{html.escape(rec['focus_area'])}</div>
                    <div class="rec-title">{html.escape(rec['title'])}</div>
                    <div class="rec-body">{html.escape(rec['action_summary'])}</div>
                    <div class="rec-impact"><strong>Expected Loyalty Impact:</strong> {html.escape(rec['expected_impact'])}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    bottom_row = st.columns(2, gap="medium")
    for idx, rec in enumerate(RECOMMENDATIONS[3:]):
        with bottom_row[idx]:
            st.markdown(
                f"""
                <div class="rec-card">
                    <div class="rec-focus">{html.escape(rec['focus_area'])}</div>
                    <div class="rec-title">{html.escape(rec['title'])}</div>
                    <div class="rec-body">{html.escape(rec['action_summary'])}</div>
                    <div class="rec-impact"><strong>Expected Loyalty Impact:</strong> {html.escape(rec['expected_impact'])}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )


def render_methodology_and_notes() -> None:
    """Render expandable methodology and data-source disclosure panels."""
    st.markdown(
        '<div class="section-heading">Research Methodology &amp; Data-Source Notes</div>'
        '<div class="section-caption">Expand the panels below to review analytical scope, definitions, and source attribution.</div>',
        unsafe_allow_html=True,
    )

    exp_col1, exp_col2 = st.columns(2, gap="medium")
    with exp_col1:
        with st.expander("Research Methodology", expanded=False):
            st.markdown(METHODOLOGY_NOTES)
    with exp_col2:
        with st.expander("Data-Source Notes & Scope Limitations", expanded=False):
            st.markdown(DATA_SOURCE_NOTES)


def render_footer() -> None:
    """Render the academic research attribution footer."""
    st.markdown(
        f'<div class="dashboard-footer">{html.escape(FOOTER_TEXT)}</div>',
        unsafe_allow_html=True,
    )


def main() -> None:
    """Application entry point."""
    st.markdown(get_custom_css(), unsafe_allow_html=True)

    try:
        full_df = get_validated_dataset()
    except DatasetValidationError as err:
        st.error(f"Dataset validation failed: {err}")
        st.stop()

    selected_section, selected_years, show_data_table = render_sidebar(full_df)
    filtered_df = full_df[full_df["Financial Year"].isin(selected_years)].copy()

    render_header()

    if not selected_years:
        st.warning(
            "No financial years are currently selected. Choose one or more financial years in the sidebar to view KPIs and charts."
        )

    if selected_section == "Full Research Dashboard":
        render_kpi_section(filtered_df, full_df, show_data_table)
        render_charts_section(filtered_df)
        render_loyalty_analysis_section()
        render_recommendations_section()
        render_methodology_and_notes()
    elif selected_section == "Executive KPIs & Dataset":
        render_kpi_section(filtered_df, full_df, show_data_table=True)
    elif selected_section == "Payment Trends Visualisations":
        render_charts_section(filtered_df)
    elif selected_section == "Customer Loyalty Analysis":
        render_loyalty_analysis_section()
    elif selected_section == "Business Recommendations":
        render_recommendations_section()
    elif selected_section == "Methodology & Data Notes":
        render_methodology_and_notes()

    render_footer()


if __name__ == "__main__":
    main()
