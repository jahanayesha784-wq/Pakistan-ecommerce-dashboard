"""Custom CSS styling for the dark navy, teal, and blue BI dashboard."""

from src.config import COLORS


def get_custom_css() -> str:
    """Return stylesheet injected into the Streamlit application."""
    return f"""
    <style>
        /* Global Canvas & Typography */
        .stApp {{
            background-color: {COLORS["bg_primary"]};
            color: {COLORS["text_primary"]};
            font-family: "Inter", "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif;
        }}

        [data-testid="stHeader"] {{
            background-color: rgba(9, 17, 31, 0.85);
            border-bottom: 1px solid {COLORS["border"]};
        }}

        [data-testid="stSidebar"] {{
            background-color: {COLORS["bg_secondary"]};
            border-right: 1px solid {COLORS["border"]};
        }}

        [data-testid="stSidebar"] * {{
            color: {COLORS["text_secondary"]};
        }}

        .block-container {{
            padding-top: 2.2rem;
            padding-bottom: 2.5rem;
            max-width: 1320px;
        }}

        /* Report Header Banner */
        .hero-header {{
            background-color: {COLORS["surface"]};
            border: 1px solid {COLORS["border"]};
            border-left: 4px solid {COLORS["teal"]};
            border-radius: 10px;
            padding: 1.5rem 1.75rem;
            margin-bottom: 1.15rem;
            box-shadow: 0 10px 28px rgba(2, 8, 23, 0.42);
        }}

        .report-kicker {{
            font-size: 0.78rem;
            font-weight: 600;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            color: {COLORS["cyan"]};
            margin-bottom: 0.35rem;
        }}

        .dashboard-title {{
            font-size: 1.85rem;
            font-weight: 700;
            line-height: 1.22;
            color: {COLORS["text_primary"]};
            margin: 0 0 0.45rem 0;
        }}

        .dashboard-subtitle {{
            font-size: 1.02rem;
            color: {COLORS["text_secondary"]};
            margin: 0 0 0.65rem 0;
        }}

        .report-citation {{
            font-size: 0.85rem;
            color: {COLORS["text_muted"]};
            margin: 0;
        }}

        /* Analytical Scope Callout */
        .scope-banner {{
            background-color: rgba(20, 184, 166, 0.08);
            border: 1px solid rgba(20, 184, 166, 0.35);
            border-radius: 8px;
            padding: 0.85rem 1.15rem;
            margin-bottom: 1.5rem;
            font-size: 0.9rem;
            line-height: 1.5;
            color: {COLORS["text_secondary"]};
        }}

        .scope-banner strong {{
            color: {COLORS["teal"]};
        }}

        /* Section Headings */
        .section-heading {{
            font-size: 1.22rem;
            font-weight: 700;
            color: {COLORS["text_primary"]};
            margin: 1.65rem 0 0.25rem 0;
            padding-bottom: 0.45rem;
            border-bottom: 1px solid {COLORS["border"]};
        }}

        .section-caption {{
            font-size: 0.88rem;
            color: {COLORS["text_muted"]};
            margin-bottom: 1rem;
        }}

        /* Modern KPI Cards */
        .kpi-card {{
            background-color: {COLORS["surface"]};
            border: 1px solid {COLORS["border"]};
            border-top: 3px solid {COLORS["cyan"]};
            border-radius: 10px;
            padding: 1.15rem 1.25rem;
            box-shadow: 0 8px 24px rgba(2, 8, 23, 0.42);
            height: 100%;
        }}

        .kpi-card.accent-teal {{
            border-top-color: {COLORS["teal"]};
        }}

        .kpi-card.accent-blue {{
            border-top-color: {COLORS["blue"]};
        }}

        .kpi-card.accent-sky {{
            border-top-color: {COLORS["sky"]};
        }}

        .kpi-label {{
            font-size: 0.78rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            color: {COLORS["text_muted"]};
            margin-bottom: 0.5rem;
        }}

        .kpi-value {{
            font-size: 1.95rem;
            font-weight: 700;
            color: {COLORS["text_primary"]};
            line-height: 1.15;
            margin-bottom: 0.45rem;
        }}

        .kpi-meta {{
            font-size: 0.83rem;
            color: {COLORS["teal"]};
            font-weight: 500;
        }}

        /* Loyalty Factor Cards */
        .factor-card {{
            background-color: {COLORS["surface"]};
            border: 1px solid {COLORS["border"]};
            border-radius: 10px;
            padding: 1.25rem 1.35rem;
            margin-bottom: 1rem;
            box-shadow: 0 6px 20px rgba(2, 8, 23, 0.35);
        }}

        .factor-header {{
            display: flex;
            flex-wrap: wrap;
            justify-content: space-between;
            align-items: center;
            gap: 0.5rem;
            margin-bottom: 0.85rem;
            padding-bottom: 0.65rem;
            border-bottom: 1px solid {COLORS["border"]};
        }}

        .factor-title {{
            font-size: 1.06rem;
            font-weight: 700;
            color: {COLORS["text_primary"]};
            margin: 0;
        }}

        .factor-badge {{
            font-size: 0.74rem;
            font-weight: 600;
            color: {COLORS["sky"]};
            background-color: rgba(56, 189, 248, 0.10);
            border: 1px solid rgba(56, 189, 248, 0.28);
            border-radius: 999px;
            padding: 0.2rem 0.65rem;
        }}

        .factor-sublabel {{
            font-size: 0.76rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            color: {COLORS["cyan"]};
            margin-bottom: 0.25rem;
        }}

        .factor-text {{
            font-size: 0.9rem;
            line-height: 1.55;
            color: {COLORS["text_secondary"]};
            margin: 0;
        }}

        .factor-grid {{
            display: grid;
            grid-template-columns: repeat(3, minmax(0, 1fr));
            gap: 1.25rem;
        }}

        @media (max-width: 900px) {{
            .factor-grid {{
                grid-template-columns: 1fr;
            }}
        }}

        /* Business Recommendation Insight Cards */
        .rec-card {{
            background-color: {COLORS["surface_elevated"]};
            border: 1px solid {COLORS["border"]};
            border-left: 4px solid {COLORS["blue"]};
            border-radius: 10px;
            padding: 1.15rem 1.25rem;
            height: 100%;
            box-shadow: 0 6px 20px rgba(2, 8, 23, 0.35);
            margin-bottom: 0.85rem;
        }}

        .rec-focus {{
            font-size: 0.74rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.06em;
            color: {COLORS["teal"]};
            margin-bottom: 0.35rem;
        }}

        .rec-title {{
            font-size: 1.02rem;
            font-weight: 700;
            color: {COLORS["text_primary"]};
            margin-bottom: 0.6rem;
            line-height: 1.35;
        }}

        .rec-body {{
            font-size: 0.88rem;
            color: {COLORS["text_secondary"]};
            line-height: 1.52;
            margin-bottom: 0.55rem;
        }}

        .rec-impact {{
            font-size: 0.84rem;
            color: {COLORS["text_muted"]};
            line-height: 1.48;
            border-top: 1px solid {COLORS["border"]};
            padding-top: 0.55rem;
            margin-top: 0.4rem;
        }}

        .rec-impact strong {{
            color: {COLORS["sky"]};
        }}

        /* Streamlit Expanders & Download Buttons */
        [data-testid="stExpander"] {{
            background-color: {COLORS["surface"]};
            border: 1px solid {COLORS["border"]};
            border-radius: 8px;
        }}

        [data-testid="stDownloadButton"] button {{
            background-color: {COLORS["surface_elevated"]};
            color: {COLORS["text_primary"]};
            border: 1px solid {COLORS["teal"]};
            border-radius: 8px;
            font-weight: 600;
        }}

        [data-testid="stDownloadButton"] button:hover {{
            background-color: rgba(20, 184, 166, 0.16);
            border-color: {COLORS["cyan"]};
            color: {COLORS["text_primary"]};
        }}

        /* Sidebar Research Card */
        .sidebar-card {{
            background-color: {COLORS["surface"]};
            border: 1px solid {COLORS["border"]};
            border-radius: 8px;
            padding: 0.9rem 1rem;
            margin-top: 0.75rem;
            font-size: 0.83rem;
            line-height: 1.48;
            color: {COLORS["text_secondary"]};
        }}

        /* Footer */
        .dashboard-footer {{
            margin-top: 2.5rem;
            padding-top: 1rem;
            border-top: 1px solid {COLORS["border"]};
            text-align: center;
            font-size: 0.84rem;
            color: {COLORS["text_muted"]};
        }}
    </style>
    """
