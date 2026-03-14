import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Page config
st.set_page_config(
    page_title="Trader Performance Dashboard",
    page_icon="📈",
    layout="wide"
)

# Load dataset
@st.cache_data
def load_data():
    return pd.read_csv("data/merged_data.csv")

merged = load_data()

# Title
st.title("📊 Trader Performance vs Market Sentiment Dashboard")
st.markdown("Analyze how market sentiment influences trader behavior and profitability.")

# Sidebar Filters
st.sidebar.header("🔎 Filters")

sentiments = st.sidebar.multiselect(
    "Select Market Sentiment",
    options=merged["classification"].unique(),
    default=merged["classification"].unique()
)

filtered_data = merged[merged["classification"].isin(sentiments)]

# Key Metrics
st.subheader("📌 Key Metrics")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Trades", len(filtered_data))
col2.metric("Average PnL", round(filtered_data["Closed PnL"].mean(), 2))
col3.metric("Max Profit", round(filtered_data["Closed PnL"].max(), 2))
col4.metric("Max Loss", round(filtered_data["Closed PnL"].min(), 2))

st.divider()

# Dataset Preview
st.subheader("📂 Dataset Preview")
st.dataframe(filtered_data.head())

st.divider()

# Charts Layout
col1, col2 = st.columns(2)

# PnL vs Sentiment
with col1:
    st.subheader("📈 Trader PnL vs Market Sentiment")

    fig, ax = plt.subplots()
    sns.boxplot(
        x="classification",
        y="Closed PnL",
        data=filtered_data,
        ax=ax
    )

    plt.xticks(rotation=45)
    st.pyplot(fig)

# Trade Frequency
with col2:
    st.subheader("📊 Trade Frequency by Sentiment")

    fig2, ax2 = plt.subplots()
    filtered_data.groupby("classification").size().plot(
        kind="bar",
        ax=ax2
    )

    ax2.set_ylabel("Number of Trades")
    st.pyplot(fig2)

st.divider()

# Trade Size Distribution
st.subheader("💰 Trade Size Distribution")

fig3, ax3 = plt.subplots()

sns.histplot(
    filtered_data["Size USD"],
    bins=30,
    ax=ax3
)

ax3.set_xlabel("Trade Size (USD)")
st.pyplot(fig3)

st.divider()

# Top Traders
st.subheader("🏆 Top Traders by Profit")

top_traders = (
    filtered_data
    .groupby("Account")["Closed PnL"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

st.dataframe(top_traders)

st.divider()

# Footer
st.markdown(
"""
---
📌 **Project:** Trader Performance vs Market Sentiment  
📊 Built using **Python, Pandas, Seaborn, and Streamlit**
"""
)