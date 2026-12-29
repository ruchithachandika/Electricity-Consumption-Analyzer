import streamlit as st
import pandas as pd

# Application title
st.set_page_config(
    page_title="Electricity Analyzer",
    layout="wide"
)

st.title("Electricity Consumption Analyzer")
st.write("Monthly Electricity Usage Monitoring")

# Sample monthly data
months = [
    "Jan", "Feb", "Mar", "Apr",
    "May", "Jun", "Jul", "Aug",
    "Sep", "Oct", "Nov", "Dec"
]

my_usage = [
    210, 180, 295, 250, 280, 350,
    120, 90, 150, 220, 190, 160
]

previous_usage = [
    200, 190, 270, 240, 260, 320,
    110, 100, 140, 200, 180, 150
]

city_average = [
    230, 210, 300, 280, 310, 370,
    150, 120, 180, 250, 230, 200
]

# Sidebar
st.sidebar.header("Account Information")

account = st.sidebar.selectbox(
    "Select account",
    ["House 1", "House 2", "House 3"]
)

st.sidebar.subheader("Analysis Options")

show_previous = st.sidebar.checkbox(
    "Show previous year data", True
)

show_city = st.sidebar.checkbox(
    "Show city average", True
)

# Create DataFrame
data = {
    "Month": months,
    "My Consumption": my_usage
}

if show_previous:
    data["Previous Year"] = previous_usage

if show_city:
    data["City Average"] = city_average

df = pd.DataFrame(data)

# Calculate average
average = sum(my_usage) / len(my_usage)
total = sum(my_usage)
highest = max(my_usage)

# Display metrics
st.subheader("Consumption Summary")

c1, c2, c3 = st.columns(3)

c1.metric("Total Consumption", str(total) + " kWh")
c2.metric("Average Monthly", str(round(average, 2)) + " kWh")
c3.metric("Highest Consumption", str(highest) + " kWh")

# Display graph
st.subheader("Monthly Electricity Consumption")

st.bar_chart(
    df.set_index("Month"),
    y=[col for col in df.columns if col != "Month"]
)

# Display table
st.subheader("Monthly Consumption Details")

st.dataframe(df, use_container_width=True)

# Highest consumption month
index = my_usage.index(highest)

st.success(
    "Highest consumption was in "
    + months[index]
    + " with "
    + str(highest)
    + " kWh"
)

st.caption(
    "Note: This first version uses sample data "
    "for demonstration."
)