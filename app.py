import streamlit as st
import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Kenya Premier League Analytics",
    page_icon="⚽",
    layout="wide"
)

# Dashboard title
st.title("⚽Kenya Premier League Player Analytics")
st.write(
    "Explore player goal-scoring statistics"
    "acrossthe 2024/2025 and 2025/2026 seasons."
)

st.divider()

# Connect to SQLite database
db_path = Path(__file__).with_name("kenya_premier_league.db")

connection = sqlite3.connect(db_path)

# Retrieve records from database
df = pd.read_sql_query(
    "SELECT * FROM player_statistics",
    connection
)

connection.close()

# Sidebar filters
st.sidebar.header("Filter Statistics")

seasons = ["All Seasons"] + sorted(df["season"].unique().tolist())

selected_season = st.sidebar.selectbox("Select Season", seasons)

# Filter by season
filtered_df = df.copy()

if selected_season != "All Seasons":
    filtered_df = filtered_df[
        filtered_df["season"] ==
selected_season
    ]

# Club filter
clubs = ["All Clubs"] + sorted(filtered_df["club"].unique().tolist())
selected_club = st.sidebar.selectbox("Select Club", clubs)

if selected_club != "All Clubs":
    filtered_df = filtered_df[
        filtered_df["club"] == selected_club
    ]

# Player Search
search_name = st.sidebar.text_input("Search Player")

if search_name:
    filtered_df = filtered_df[
filtered_df["player_name"].str.contains(
    search_name,
    case=False,
    na=False
)
    ]

# Summary Statistics
st.subheader("Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Player Records", len(filtered_df))
col2.metric("Clubs Represented",filtered_df["club"].nunique())
col3.metric("Combined Goals", int(filtered_df["goals"].sum()))

st.divider()

# Player statistics table
st.subheader("Player Statistics")

display_df = filtered_df.drop(
    columns=["id"],
    errors="ignore"
).sort_values(
    by="goals",
    ascending=False
)

st.dataframe(
    display_df,
    use_container_width=True,
    hide_index=True
)

# Top 5 Goal Scorers Chart
st.subheader("Top 5 Goal Scorers")

if not display_df.empty:
    top_scorers = display_df.nlargest(5, "goals") # nlargest(5, "goals") selects the five records with the highest goals

    top_scorers = top_scorers.sort_values(
        by="goals",
        ascending=True
    )

    fig, ax = plt.subplots(figsize=(10, 5))

    # barh() creates a horizontal bar chart
    ax.barh( 
        top_scorers["player_name"],
        top_scorers["goals"]
    )

    ax.set_xlabel("Goals Scored")
    ax.set_ylabel("Players")
    ax.set_title("Top 5 Goal Scorers")

    st.pyplot (fig) # st.pyplot (fig) displays the Matplotlib chart in  Streamlit

    plt.close(fig)

else:
    st.info("No player records available for this section.")

# Goals Scored by Club
st.subheader("Goals Scored by Club")

if not display_df.empty:

    club_goals = (
        display_df.groupby("club")["goals"].sum().sort_values(ascending=True)
    )

    fig, ax = plt.subplots(figsize=(10, 7))
    club_goals.plot(kind="barh", ax=ax)

    ax.set_xlabel("Combined Goals")
    ax.set_ylabel("Club")
    ax.set_title("Player Goal Contributions by Club")

    st.pyplot(fig)

    plt.close(fig)

st.caption(
    "Data source: Kenya Football Data."
    "Statistics represent the collected top-scorer records."
)