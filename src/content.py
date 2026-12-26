"""Qualitative research content for customer loyalty, recommendations, and notes."""

from typing import TypedDict


class LoyaltyFactor(TypedDict):
    title: str
    pillar: str
    explanation: str
    business_importance: str
    practical_recommendation: str


class RecommendationCard(TypedDict):
    title: str
    focus_area: str
    action_summary: str
    expected_impact: str


LOYALTY_FACTORS: list[LoyaltyFactor] = [
    {
        "title": "Trust and Payment Security",
        "pillar": "Risk Reduction & Digital Confidence",
        "explanation": (
            "In Pakistan's e-commerce ecosystem, historical reliance on Cash-on-Delivery (COD) "
            "reflects consumer hesitation toward prepaid online transactions due to concerns over "
            "fraud, unauthorized deductions, and opaque refund mechanisms. As digital channels "
            "expand across mobile wallets, Raast, and card rails, perceived transaction safety "
            "remains foundational to repeat digital purchasing."
        ),
        "business_importance": (
            "Customers who trust a platform's checkout security and payment accountability are "
            "far more willing to shift from trial COD orders to prepaid, habitual digital "
            "purchases, lowering merchant return-to-origin (RTO) losses and building durable brand credibility."
        ),
        "practical_recommendation": (
            "Deploy regulated payment gateways with two-factor authentication, display clear "
            "transaction confirmation receipts, communicate explicit buyer-protection policies "
            "at checkout, and streamline automated digital refunds."
        ),
    },
    {
        "title": "Product and Service Quality",
        "pillar": "Expectation–Confirmation Alignment",
        "explanation": (
            "Customer satisfaction depends heavily on whether delivered goods match their online "
            "listings in authenticity, specifications, condition, and packaging. Discrepancies "
            "between promotional imagery and actual merchandise remain a frequent friction point "
            "across Pakistani online marketplaces and social-commerce sellers."
        ),
        "business_importance": (
            "Consistent product quality validates the buyer's initial purchase decision and "
            "prevents post-purchase dissonance. In competitive retail categories, reliable "
            "quality differentiates established platforms from opportunistic sellers and drives organic word-of-mouth."
        ),
        "practical_recommendation": (
            "Enforce seller verification and pre-dispatch quality audits, mandate accurate "
            "high-resolution product photography and detailed sizing/specification tables, and "
            "highlight verified buyer reviews."
        ),
    },
    {
        "title": "Delivery and Logistics Reliability",
        "pillar": "Last-Mile Fulfilment Execution",
        "explanation": (
            "E-commerce trust is physically tested during order fulfilment and last-mile delivery. "
            "Unannounced dispatch delays, poor courier communication, damaged parcels, and "
            "inconsistent delivery timelines across urban and secondary cities erode customer "
            "confidence even when the digital storefront performs well."
        ),
        "business_importance": (
            "Dependable and predictable delivery directly reinforces operational reliability, "
            "reduces cancelled COD orders, and turns first-time shoppers into repeat buyers who "
            "rely on the platform for time-sensitive or routine household purchases."
        ),
        "practical_recommendation": (
            "Integrate real-time courier tracking milestones with automated SMS/WhatsApp "
            "notifications, establish realistic city-tier delivery windows, and benchmark "
            "third-party logistics partners on on-time handover and parcel integrity."
        ),
    },
    {
        "title": "Pricing and Perceived Value",
        "pillar": "Transparent Total Cost & Utility",
        "explanation": (
            "Pakistani online shoppers are highly value-conscious and routinely compare total "
            "landed costs—including item price, shipping fees, platform surcharges, and digital "
            "payment incentives—across competing apps, websites, and physical retail markets."
        ),
        "business_importance": (
            "Hidden fees at checkout trigger immediate cart abandonment and distrust, whereas "
            "transparent pricing paired with reliable quality creates strong perceived value that "
            "sustains customer retention beyond one-off promotional discounts."
        ),
        "practical_recommendation": (
            "Present itemized pricing upfront before checkout, eliminate surprise handling fees, "
            "bundle value-added perks such as free-shipping thresholds or digital-payment "
            "cashback partnerships, and align loyalty rewards with repeat orders."
        ),
    },
    {
        "title": "Customer Satisfaction and Complaint Handling",
        "pillar": "Service Recovery & Post-Purchase Retention",
        "explanation": (
            "Overall satisfaction is shaped not only by trouble-free transactions, but also by "
            "how effectively a business resolves errors when deliveries fail, items arrive "
            "defective, or payment reconciliations stall. Slow or unresponsive support turns "
            "minor operational mishaps into permanent customer defection."
        ),
        "business_importance": (
            "Structured and empathetic service recovery can convert dissatisfied buyers into "
            "loyal advocates. Conversely, unresolved complaints rapidly damage brand reputation "
            "across social media and review communities, raising customer acquisition costs."
        ),
        "practical_recommendation": (
            "Maintain accessible omnichannel support (in-app chat, WhatsApp, and phone), publish "
            "clear return/exchange timelines, empower frontline agents to issue rapid replacements "
            "or wallet credits, and track recurring root causes of complaints."
        ),
    },
]

RECOMMENDATIONS: list[RecommendationCard] = [
    {
        "title": "Improve payment security and transaction transparency.",
        "focus_area": "Checkout & Payment Trust",
        "action_summary": (
            "Standardize secure digital payment rails (Raast, regulated wallets, 3DS cards), "
            "provide instant itemized receipts, and clearly state refund turnaround rules prior "
            "to payment confirmation."
        ),
        "expected_impact": (
            "Reduces prepaid checkout hesitation and accelerates migration from Cash-on-Delivery "
            "toward lower-cost, higher-retention digital payments."
        ),
    },
    {
        "title": "Maintain product quality and accurate product descriptions.",
        "focus_area": "Merchandising & Seller Governance",
        "action_summary": (
            "Audit third-party sellers, require standardized specification sheets and unedited "
            "product visuals, and penalize listings with repeated quality-mismatch returns."
        ),
        "expected_impact": (
            "Strengthens expectation confirmation upon unboxing, lowers return rates, and "
            "builds durable category credibility."
        ),
    },
    {
        "title": "Improve delivery tracking and fulfilment reliability.",
        "focus_area": "Logistics & Last-Mile Operations",
        "action_summary": (
            "Provide live shipment tracking from warehouse dispatch to doorstep handover, "
            "improve protective packaging, and diversify courier partners across regional corridors."
        ),
        "expected_impact": (
            "Minimizes delivery anxiety and failed handovers while establishing predictable "
            "fulfilment performance as a competitive differentiator."
        ),
    },
    {
        "title": "Offer transparent pricing and meaningful value.",
        "focus_area": "Pricing Integrity & Value Retention",
        "action_summary": (
            "Display full landed costs early in the shopping journey, remove unexpected checkout "
            "surcharges, and design loyalty perks around repeat convenience and verified savings."
        ),
        "expected_impact": (
            "Lowers checkout abandonment and fosters sustainable repeat purchasing rather than "
            "discount-only deal hopping."
        ),
    },
    {
        "title": "Improve complaint resolution and after-sales support.",
        "focus_area": "Service Recovery & Relationship Management",
        "action_summary": (
            "Establish dedicated post-purchase dispute workflows with clear resolution SLAs, "
            "frictionless return pickups, and proactive follow-up on escalated cases."
        ),
        "expected_impact": (
            "Converts post-purchase satisfaction into long-term customer loyalty and positive "
            "word-of-mouth advocacy."
        ),
    },
]

METHODOLOGY_NOTES = """
**Research Design & Analytical Framework**

This dashboard supports the Business Writing research study *"From Customer Satisfaction to Customer Loyalty: An Evidence-Based Analysis of Pakistan's E-commerce Industry."* The analysis combines two complementary evidence streams:

1. **Macro Payment Infrastructure Indicators (Quantitative):** Three consecutive fiscal-year observations (FY2022–23, FY2023–24, and FY2024–25) from the State Bank of Pakistan (SBP) capturing total retail payment transaction volume (in billions) and the share of transactions conducted via digital channels (%). All growth rates and percentage-point shifts are computed programmatically from the verified CSV dataset.
2. **E-Commerce Loyalty Synthesis (Qualitative):** Evidence-based qualitative synthesis examining the five primary operational and experiential factors linking customer satisfaction to long-term customer loyalty in Pakistan's e-commerce market. In strict adherence to empirical integrity, no synthetic survey scores, weights, or fabricated rankings are assigned to qualitative loyalty factors.
"""

DATA_SOURCE_NOTES = """
**Source Attribution & Scope Boundaries**

- **Primary Quantitative Source:** State Bank of Pakistan (SBP) Retail Payment Indicators covering Financial Years **FY2022–23**, **FY2023–24**, and **FY2024–25**.
- **Scope Clarification:** SBP retail payment figures reflect **economy-wide retail payment activity** (including mobile banking, internet banking, branchless banking/wallets, cards, and over-the-counter channels) rather than e-commerce-only checkout volume or direct customer loyalty survey metrics.
- **Interpretation Guidance:** The rapid expansion from 4.7 billion transactions (76% digital share) in FY2022–23 to 9.1 billion transactions (88% digital share) in FY2024–25 demonstrates maturing digital payment readiness across Pakistan—creating an enabling foundation for e-commerce businesses, while long-term loyalty still depends on trust, quality, fulfilment, pricing transparency, and after-sales support.
"""
