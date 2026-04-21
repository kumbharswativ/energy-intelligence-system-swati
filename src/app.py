import streamlit as st
import plotly.express as px
from data_loader import load_data

st.set_page_config(page_title="Energy Intelligence System", layout="wide")

st.title("Energy Intelligence System")
st.subheader("U.S. Oil & Gas Production Analysis Dashboard")

# Load real EIA data
df = load_data()

# Sidebar
st.sidebar.header("Filters")

regions = sorted(df["Region"].unique())
selected_region = st.sidebar.selectbox("Select Region", regions)

# Filter selected region
filtered_df = df[df["Region"] == selected_region].copy()

# Show data preview
st.write("### Real EIA Production Data")
st.dataframe(filtered_df)

# KPI cards
latest_row = filtered_df.sort_values("Year").iloc[-1]
first_row = filtered_df.sort_values("Year").iloc[0]

latest_value = latest_row["Production"]
growth = ((latest_value - first_row["Production"]) / first_row["Production"]) * 100

col1, col2 = st.columns(2)

with col1:
    st.metric(
        label="Latest Production Estimate",
        value=f"{latest_value:,.0f} {filtered_df['units'].iloc[0]}"
    )

with col2:
    st.metric(
        label="Growth Since 2015",
        value=f"{growth:.2f}%"
    )

# Trend chart
fig = px.line(
    filtered_df,
    x="Year",
    y="Production",
    markers=True,
    title=f"Crude Oil Production Trend for {selected_region}"
)

st.plotly_chart(fig, use_container_width=True)

# Region comparison
st.write("### Regional Comparison")
comparison_df = df.groupby("Region", as_index=False)["Production"].sum()

fig2 = px.bar(
    comparison_df,
    x="Region",
    y="Production",
    title="Total Production by Region (2015–2023)"
)

st.plotly_chart(fig2, use_container_width=True)