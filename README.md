# E-Commerce Customer Loyalty & Digital Payment Trends in Pakistan

Interactive Streamlit Business Intelligence dashboard supporting the Business Writing research report:

**"From Customer Satisfaction to Customer Loyalty: An Evidence-Based Analysis of Pakistan's E-commerce Industry."**

## Overview

This dashboard integrates macro-level retail payment indicators from the **State Bank of Pakistan (SBP)** (FY2022–23 to FY2024–25) with qualitative e-commerce customer loyalty research to examine how Pakistan's rapid shift toward digital payments intersects with the drivers of repeat purchase behaviour and long-term customer retention.

> **Analytical Scope Note:** The quantitative figures presented in this dashboard reflect overall retail payment system indicators published by the State Bank of Pakistan (SBP) rather than direct e-commerce customer loyalty measurements.

## Project Structure

```text
DASHBOARD/
├── app.py                     # Main Streamlit application entry point
├── requirements.txt           # Python dependencies
├── README.md                  # Project documentation
├── data/
│   └── payment_trends.csv     # SBP retail payment dataset (FY2022–23 to FY2024–25)
└── src/
    ├── __init__.py
    ├── config.py              # Theme palette, titles, and layout constants
    ├── content.py             # Qualitative loyalty factors, recommendations, and notes
    ├── data_loader.py         # CSV loading, schema validation, and metric calculations
    ├── charts.py              # Interactive Plotly Express & Graph Objects visualisations
    └── styles.py              # Custom dark navy & teal CSS styling
```

## Setup & Running Locally

1. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Streamlit application:**

   ```bash
   streamlit run app.py
   ```

3. Open the local URL printed by Streamlit (typically `http://localhost:8501`) in your browser.

## Key Features

- **Executive KPI Summary:** Latest retail payment volume (`9.1B`), latest digital payment share (`88%`), cumulative transaction growth (`+93.6%`), and digital share expansion (`+12 percentage points`), dynamically computed from the validated CSV dataset.
- **Interactive Plotly Visualisations:**
  1. Retail Payment Transaction Growth (Bar Chart)
  2. Digital Payment Share Trend Across Financial Years (Line Chart)
  3. Year-over-Year Transaction Growth Percentage (Bar Chart)
  4. Digital Payment Share Increase Comparison (Grouped Percentage-Point Comparison)
- **Qualitative Customer Loyalty Analysis:** Evidence-based examination of five core loyalty drivers (trust & payment security, product & service quality, delivery & logistics reliability, pricing & perceived value, and customer satisfaction & complaint handling) without fabricated scores or rankings.
- **Strategic Business Recommendations:** Actionable guidance cards for Pakistani e-commerce operators.
- **Interactive Controls:** Financial year filter, sidebar section navigation, expandable methodology and data-source notes, and downloadable CSV export.

## Data Source

State Bank of Pakistan (SBP) — Retail Payment Indicators (FY2022–23, FY2023–24, FY2024–25).
