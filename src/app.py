import streamlit as st
import plotly.express as px
from data_loader import load_data
from forecast import forecast_production
from ai_summary import generate_summary
import folium
from streamlit_folium import st_folium
from map_utils import add_coordinates
from chat_agent import answer_question
import pandas as pd

st.set_page_config(page_title="Energy Intelligence System", layout="wide")

st.title("Energy Intelligence System")
st.subheader("U.S. Oil & Gas Production Analysis Dashboard")

# Load real EIA data
df = load_data()

# Sidebar
st.sidebar.header("Filters")

regions = sorted(df["Region"].unique())
selected_region = st.sidebar.selectbox("Select Region", regions)

selected_year = st.sidebar.slider(
    "Select Year",
    min_value=int(df["Year"].min()),
    max_value=2030,
    value=2023
)

st.write("### Geographic Production Map")

latest_map_df = df[df["Year"] == df["Year"].max()].copy()
latest_map_df = add_coordinates(latest_map_df)

m = folium.Map(location=[39.5, -98.35], zoom_start=4)

max_prod = latest_map_df["Production"].max()

for _, row in latest_map_df.iterrows():
    radius = 8 + (row["Production"] / max_prod) * 22

    folium.CircleMarker(
        location=[row["lat"], row["lon"]],
        radius=radius,
        tooltip=row["Region"],
        popup=(
            f"<b>{row['Region']}</b><br>"
            f"Latest Production: {row['Production']:,.0f} MBBL<br>"
            f"Year: {row['Year']}"
        ),
        fill=True,
        fill_opacity=0.7,
    ).add_to(m)

map_data = st_folium(m, width=900, height=450)

if map_data and map_data.get("last_object_clicked_tooltip"):
    clicked_region = map_data["last_object_clicked_tooltip"]
    if clicked_region in regions:
        selected_region = clicked_region
        st.info(f"Map selected region: {selected_region}")

# Filter selected region
filtered_df = df[df["Region"] == selected_region].copy()

# Forecast data
combined_df = forecast_production(filtered_df, forecast_end_year=2030)

combined_all = []

for region in df["Region"].unique():
    region_df = df[df["Region"] == region].copy()
    combined_all.append(forecast_production(region_df, forecast_end_year=2030))

combined_all_df = pd.concat(combined_all, ignore_index=True)

# Data shown up to selected year
display_df = combined_df[combined_df["Year"] <= selected_year].copy()

st.write("### Production Data with Forecast")
st.dataframe(display_df)

# KPI calculations
selected_row = combined_df[combined_df["Year"] == selected_year]

if not selected_row.empty:
    projected_value = float(selected_row.iloc[0]["Production"])
    projected_type = selected_row.iloc[0]["Type"]
else:
    projected_value = None
    projected_type = "N/A"

latest_actual = float(filtered_df.sort_values("Year").iloc[-1]["Production"])
first_actual = float(filtered_df.sort_values("Year").iloc[0]["Production"])
historical_growth = ((latest_actual - first_actual) / first_actual) * 100

projected_growth = ((projected_value - latest_actual) / latest_actual) * 100 if projected_value is not None else 0

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label=f"Projected Production ({selected_year})",
        value=f"{projected_value:,.0f} MBBL" if projected_value is not None else "N/A"
    )

with col2:
    st.metric(
        label="Data Type",
        value=projected_type
    )

with col3:
    st.metric(
        label="Growth vs Latest Actual",
        value=f"{projected_growth:.2f}%"
    )

st.write("### AI Investment Insight")

if projected_type == "Actual":
    st.markdown(f"""
    **Insight for {selected_region}:**

    This is historical data (Actual).

    Production for {selected_year} is {projected_value:,.0f} MBBL.

    This helps understand past performance trends.
    """)
else:
    summary = generate_summary(selected_region, projected_value, projected_growth)
    st.markdown(summary)


st.write(f"### Historical Growth (2015–{int(filtered_df['Year'].max())})")
st.write(f"**{historical_growth:.2f}%**")

st.write("The chart below shows actual historical production and forecasted future values based on trend analysis.")


st.write("### Conversational AI Analyst")

user_question = st.chat_input("Ask about regional production, forecasts, or KPIs")

if user_question:
    response = answer_question(
        user_question,
        combined_all_df,
        selected_region,
        selected_year
    )

    st.markdown(f"**You asked:** {user_question}")
    st.markdown(response)

# Forecast chart
fig = px.line(
    combined_df,
    x="Year",
    y="Production",
    color="Type",
    markers=True,
    title=f"Actual vs Forecast Production for {selected_region}"
)

# Vertical line effect using annotation
fig.add_vline(
    x=filtered_df["Year"].max(),
    line_dash="dash",
    line_color="gray"
)

st.plotly_chart(fig, use_container_width=True)

# Regional comparison using latest actual year
latest_year = df["Year"].max()
comparison_df = df[df["Year"] == latest_year].copy()

st.write(f"### Regional Comparison for {latest_year}")

fig2 = px.bar(
    comparison_df,
    x="Region",
    y="Production",
    title=f"Production by Region in {latest_year}"
)

st.plotly_chart(fig2, use_container_width=True)