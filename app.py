import streamlit as st
import pandas as pd
import plotly.express as px

# Load data
matches = pd.read_csv('data/matches.csv')
deliveries = pd.read_csv('data/deliveries.csv')

st.title("🏏 IPL Data Dashboard")

# Filter by team or season
selected_season = st.selectbox("Select Season", matches['season'].unique())
filtered_matches = matches[matches['season'] == selected_season]

# Total matches in that season
st.metric("Total Matches", filtered_matches.shape[0])

# Top Run Scorers
top_batsmen = deliveries[deliveries['match_id'].isin(filtered_matches['id'])] \
    .groupby('batsman')['batsman_runs'].sum().sort_values(ascending=False).head(10)

fig = px.bar(x=top_batsmen.index, y=top_batsmen.values, title="Top 10 Run Scorers")
st.plotly_chart(fig)
