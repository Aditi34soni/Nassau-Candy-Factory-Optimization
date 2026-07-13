import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="Nassau Candy Factory Optimization",
    page_icon="🍬",
    layout="wide"
)

# ----------------------------------
# LOAD DATA
# ----------------------------------

@st.cache_data
def load_data():
    data = pd.read_csv("nassau_processed_data.csv")

    recommendations = pd.read_csv(
        "factory_reallocation_recommendations.csv"
    )

    return data, recommendations


df, recommendations = load_data()

# ----------------------------------
# GLOBAL METRICS
# ----------------------------------

recommendation_coverage = (
    (
        recommendations["Recommendation"] != "KEEP CURRENT"
    ).sum()
    / len(recommendations)
) * 100

avg_lead_reduction = recommendations[
    "Lead Time Reduction %"
].mean()

avg_profit_stability = recommendations[
    "Profit Stability Score"
].mean()

avg_confidence = recommendations[
    "Scenario Confidence Score"
].mean()

# ----------------------------------
# TITLE
# ----------------------------------

st.title(
    "🍬 Nassau Candy Factory Reallocation & Shipping Optimization"
)

st.markdown(
    """
    Decision intelligence dashboard for analysing shipping performance
    and identifying factory reallocation opportunities.
    """
)

# ----------------------------------
# EXECUTIVE SUMMARY
# ----------------------------------

st.header("📌 Executive Summary")

kpi1, kpi2, kpi3, kpi4 = st.columns(4)

kpi1.metric(
    "Average Lead Time Reduction",
    f"{avg_lead_reduction:.2f}%"
)

kpi2.metric(
    "Profit Stability Score",
    f"{avg_profit_stability:.2f}"
)

kpi3.metric(
    "Scenario Confidence",
    f"{avg_confidence:.2f}%"
)

kpi4.metric(
    "Recommendation Coverage",
    f"{recommendation_coverage:.2f}%"
)

# ----------------------------------
# SIDEBAR
# ----------------------------------

st.sidebar.header("Dashboard Filters")

selected_product = st.sidebar.selectbox(
    "Select Product",
    sorted(df["Product Name"].dropna().unique())
)

selected_region = st.sidebar.selectbox(
    "Select Region",
    ["All"] + sorted(
        df["Region"].dropna().unique().tolist()
    )
)

selected_ship_mode = st.sidebar.selectbox(
    "Select Ship Mode",
    ["All"] + sorted(
        df["Ship Mode"].dropna().unique().tolist()
    )
)

# ----------------------------------
# FILTER DATA
# ----------------------------------

filtered_df = df[
    df["Product Name"] == selected_product
].copy()

if selected_region != "All":
    filtered_df = filtered_df[
        filtered_df["Region"] == selected_region
    ]

if selected_ship_mode != "All":
    filtered_df = filtered_df[
        filtered_df["Ship Mode"] == selected_ship_mode
    ]

# ----------------------------------
# OPERATIONAL PERFORMANCE
# ----------------------------------

st.header("📊 Operational Performance Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Orders",
    f"{len(filtered_df):,}"
)

col2.metric(
    "Average Lead Time",
    f"{filtered_df['Operational Lead Time'].mean():.2f} Days"
)

col3.metric(
    "Average Shipping Distance",
    f"{filtered_df['Shipping Distance KM'].mean():.0f} KM"
)

col4.metric(
    "Average Gross Profit",
    f"${filtered_df['Gross Profit'].mean():.2f}"
)

# ----------------------------------
# PRODUCT RECOMMENDATION
# ----------------------------------

st.header("🏭 Factory Reallocation Recommendation")

product_recommendation = recommendations[
    recommendations["Product Name"] == selected_product
]

if not product_recommendation.empty:

    recommendation = product_recommendation.iloc[0]

    rec_col1, rec_col2 = st.columns(2)

    with rec_col1:
        st.subheader("Current Configuration")

        st.write(
            "Current Factory:",
            recommendation["Current Factory"]
        )

    with rec_col2:
        st.subheader("Recommended Configuration")

        st.write(
            "Recommended Factory:",
            recommendation["Factory"]
        )

        st.write(
            "Decision:",
            recommendation["Recommendation"]
        )

    st.metric(
        "Expected Lead Time Reduction",
        f"{recommendation['Lead Time Reduction %']:.2f}%"
    )

else:
    st.info(
        "No factory recommendation is available for this product."
    )

# ----------------------------------
# RISK & IMPACT PANEL
# ----------------------------------

st.header("⚠️ Risk & Impact Panel")

if not product_recommendation.empty:

    risk_col1, risk_col2, risk_col3 = st.columns(3)

    risk_col1.metric(
        "Profit Stability Score",
        f"{recommendation['Profit Stability Score']:.2f}"
    )

    risk_col2.metric(
        "Scenario Confidence",
        f"{recommendation['Scenario Confidence Score']:.2f}%"
    )

    risk_col3.metric(
        "Optimization Score",
        f"{recommendation['Optimization Score']:.2f}"
    )

    risk = recommendation["Risk Level"]
    decision = recommendation["Recommendation"]

    if decision == "REALLOCATE":

        if risk == "Low Risk":
            st.success(
                "Low reallocation risk — recommended to reallocate."
            )

        elif risk == "Medium Risk":
            st.warning(
                "Moderate reallocation risk — management review recommended."
            )

        else:
            st.error(
                "High reallocation risk — reassess before implementation."
            )

    elif decision == "REVIEW":

        st.warning(
            "Manual review recommended before changing the factory."
        )

    else:
        st.info(
            "Retain the current factory. Reallocation is not recommended."
        )

# ----------------------------------
# FACTORY PERFORMANCE ANALYSIS
# ----------------------------------

st.header("📦 Factory Performance Analysis")

factory_analysis = (
    df.groupby("Factory")
    .agg(
        Average_Lead_Time=(
            "Operational Lead Time",
            "mean"
        ),
        Average_Distance_KM=(
            "Shipping Distance KM",
            "mean"
        ),
        Total_Gross_Profit=(
            "Gross Profit",
            "sum"
        )
    )
    .reset_index()
)

st.dataframe(
    factory_analysis,
    use_container_width=True,
    hide_index=True
)

# ----------------------------------
# FACTORY PERFORMANCE CHARTS
# ----------------------------------

st.header("📊 Factory Performance Charts")

chart_col1, chart_col2 = st.columns(2)

with chart_col1:

    st.subheader("Average Lead Time by Factory")

    fig1, ax1 = plt.subplots()

    ax1.bar(
        factory_analysis["Factory"],
        factory_analysis["Average_Lead_Time"]
    )

    ax1.set_ylabel("Lead Time (Days)")
    ax1.set_xlabel("Factory")

    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    st.pyplot(fig1)
    plt.close(fig1)


with chart_col2:

    st.subheader("Average Shipping Distance by Factory")

    fig2, ax2 = plt.subplots()

    ax2.bar(
        factory_analysis["Factory"],
        factory_analysis["Average_Distance_KM"]
    )

    ax2.set_ylabel("Distance (KM)")
    ax2.set_xlabel("Factory")

    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    st.pyplot(fig2)
    plt.close(fig2)


chart_col3, chart_col4 = st.columns(2)

with chart_col3:

    st.subheader("Gross Profit by Factory")

    fig3, ax3 = plt.subplots()

    ax3.bar(
        factory_analysis["Factory"],
        factory_analysis["Total_Gross_Profit"]
    )

    ax3.set_ylabel("Gross Profit")
    ax3.set_xlabel("Factory")

    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    st.pyplot(fig3)
    plt.close(fig3)


with chart_col4:

    st.subheader("Orders by Factory")

    factory_orders = (
        df["Factory"]
        .value_counts()
        .rename_axis("Factory")
        .reset_index(name="Orders")
    )

    fig4, ax4 = plt.subplots()

    ax4.bar(
        factory_orders["Factory"],
        factory_orders["Orders"]
    )

    ax4.set_ylabel("Number of Orders")
    ax4.set_xlabel("Factory")

    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    st.pyplot(fig4)
    plt.close(fig4)

# ----------------------------------
# RECOMMENDATION & RISK DISTRIBUTION
# ----------------------------------

st.header("📈 Recommendation & Risk Distribution")

pie_col1, pie_col2 = st.columns(2)

with pie_col1:

    st.subheader("Recommendation Distribution")

    recommendation_counts = (
        recommendations["Recommendation"]
        .value_counts()
    )

    fig5, ax5 = plt.subplots()

    ax5.pie(
        recommendation_counts.values,
        labels=recommendation_counts.index,
        autopct="%1.1f%%",
        startangle=90
    )

    ax5.axis("equal")

    st.pyplot(fig5)
    plt.close(fig5)


with pie_col2:

    st.subheader("Risk Level Distribution")

    risk_counts = (
        recommendations["Risk Level"]
        .value_counts()
    )

    fig6, ax6 = plt.subplots()

    ax6.pie(
        risk_counts.values,
        labels=risk_counts.index,
        autopct="%1.1f%%",
        startangle=90
    )

    ax6.axis("equal")

    st.pyplot(fig6)
    plt.close(fig6)

# ----------------------------------
# TOP 10 REALLOCATION OPPORTUNITIES
# ----------------------------------

st.header(
    "🏆 Top 10 Factory Reallocation Opportunities"
)

top_10_recommendations = (
    recommendations[
        recommendations["Recommendation"] == "REALLOCATE"
    ]
    .sort_values(
        "Optimization Score",
        ascending=False
    )
    .head(10)
)

top_10_display = top_10_recommendations[
    [
        "Product Name",
        "Current Factory",
        "Factory",
        "Lead Time Reduction %",
        "Risk Level",
        "Optimization Score"
    ]
].copy()

top_10_display.rename(
    columns={
        "Factory": "Recommended Factory"
    },
    inplace=True
)

st.dataframe(
    top_10_display,
    use_container_width=True,
    hide_index=True
)

# ----------------------------------
# REALLOCATION RECOMMENDATION DASHBOARD
# ----------------------------------

st.header(
    "🎯 Reallocation Recommendation Dashboard"
)

display_columns = [
    "Product Name",
    "Current Factory",
    "Factory",
    "Lead Time Reduction %",
    "Estimated Logistics Impact %",
    "Risk Level",
    "Optimization Score",
    "Recommendation"
]

recommendation_dashboard = (
    recommendations[display_columns]
    .rename(
        columns={
            "Factory": "Recommended Factory"
        }
    )
    .sort_values(
        "Optimization Score",
        ascending=False
    )
)

st.dataframe(
    recommendation_dashboard,
    use_container_width=True,
    hide_index=True
)

# ----------------------------------
# EXECUTIVE DECISION SUMMARY
# ----------------------------------

st.header("📋 Executive Decision Summary")

reallocation_count = (
    recommendations["Recommendation"] == "REALLOCATE"
).sum()

review_count = (
    recommendations["Recommendation"] == "REVIEW"
).sum()

keep_current_count = (
    recommendations["Recommendation"] == "KEEP CURRENT"
).sum()

st.write(
    f"""
    The factory optimization analysis identified
    **{reallocation_count} products** with strong factory
    reassignment opportunities.

    **{review_count} products** require management review.

    **{keep_current_count} products** should retain their
    current factory configuration.

    The recommendation system achieved an average scenario
    confidence score of approximately **{avg_confidence:.2f}%**.

    Recommendation coverage across the product portfolio is
    **{recommendation_coverage:.2f}%**.

    The system supports management decision-making by balancing
    shipping efficiency with a logistics-based profit stability proxy.
    """
)