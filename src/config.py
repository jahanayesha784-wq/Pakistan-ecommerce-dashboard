"""Design tokens, report metadata, and application constants."""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "payment_trends.csv"

REPORT_TITLE = (
    "From Customer Satisfaction to Customer Loyalty: "
    "An Evidence-Based Analysis of Pakistan's E-commerce Industry"
)
DASHBOARD_TITLE = "E-Commerce Customer Loyalty & Digital Payment Trends in Pakistan"
DASHBOARD_SUBTITLE = (
    "An evidence-based analysis of digital payment trends and customer loyalty factors."
)
FOOTER_TEXT = (
    "Prepared for academic research and business analysis | "
    "Data source: State Bank of Pakistan (SBP) | FY2022–FY2025"
)

SCOPE_DISCLOSURE = (
    "Analytical Scope Disclosure: The quantitative indicators displayed in this dashboard "
    "represent overall retail payment system data published by the State Bank of Pakistan (SBP), "
    "not direct e-commerce customer loyalty measurements. They serve as macro-level digital "
    "adoption context alongside qualitative e-commerce loyalty research."
)

# Dark navy, teal, cyan, and corporate blue design palette
COLORS = {
    "bg_primary": "#09111F",
    "bg_secondary": "#0C1628",
    "surface": "#101E33",
    "surface_elevated": "#15253E",
    "border": "#1F3656",
    "border_accent": "#14B8A6",
    "text_primary": "#F8FAFC",
    "text_secondary": "#CBD5E1",
    "text_muted": "#94A3B8",
    "teal": "#14B8A6",
    "cyan": "#06B6D4",
    "sky": "#38BDF8",
    "blue": "#3B82F6",
    "navy_bar": "#1E3A5F",
    "grid": "rgba(148, 163, 184, 0.14)",
    "plot_bg": "rgba(16, 30, 51, 0.0)",
}

NAV_SECTIONS = [
    "Full Research Dashboard",
    "Executive KPIs & Dataset",
    "Payment Trends Visualisations",
    "Customer Loyalty Analysis",
    "Business Recommendations",
    "Methodology & Data Notes",
]
