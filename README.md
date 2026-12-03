# Kenya-football-data-engine-v2
## Project End of Module capstone
<<<<<<< HEAD

## 1. Project Title: Kenyan Premier League Player Performance Tracking and Analytics System

2. Problem Statement

Kenyan Premier League statistics can be scattered across sources and seasons, making it difficult to organize and review player performance consistently. This project addresses that challenge with a data pipeline and dashboard focused on available top-scorer statistics.

The current dataset contains player, club, goal and season information collected from Kenya Football Data for the 2024/2025 and 2025/2026 seasons. It supports exploration of those records, but it does not represent every player appearance or every match statistic in the league.

## 3. Project Objectives
=======
## 1. Project Title: Kenyan Premier League Player Performance Tracking and Analytics System

## 2. Problem Statement
Kenyan Premier League statistics can be scattered across sources and seasons, making it difficult to organize and review player performance consistently. This project addresses that challenge with a data pipeline and dashboard focused on available top-scorer statistics.

The current dataset contains player, club, goal and season information collected from Kenya Football Data for the 2024/2025 and 2025/2026 seasons. It supports exploration of those records, but it does not represent every player appearance or every match statistic in the league.

## 3. Project Objectives

**General Objective**

To build a Python-based application that collects, cleans, stores and presents Kenyan Premier League top-scorer statistics across the 2024/2025 and 2025/2026 seasons.

**Specific Objectives**

- Collect and organize available top-scorer statistics from Kenya Football Data.
- Inspect the collected records and remove the identified exact duplicate.
- Store the cleaned records in an SQLite database.
- Use SQL to filter and sort records and limit query results.
- Provide an interactive dashboard for exploring player goal statistics by season, club and player search.
- Present key dataset metrics and goal-scoring charts.

## 4. Implemented Solution

The application uses Python Requests and BeautifulSoup to collect top-scorer data from Kenya Football Data for the two seasons. Season data was saved in separate CSV files, then combined into a dataset of 473 records. Pandas inspection identified one exact duplicate; removing it left 472 records.

The cleaned data was imported into the SQLite database `kenya_premier_league.db`, in the `player_statistics` table. SQL queries were tested for filtering, sorting and applying `LIMIT`.

A Streamlit dashboard provides season and club filters, player search, overview metrics and a player statistics table. It also displays a Matplotlib Top 5 Goal Scorers chart and a club goal-contribution chart.

The club chart totals goals recorded for players in the collected top-scorer dataset. These totals do not represent all goals scored by each club in the league.

## 5. Implemented Application Features

- **Data collection:** Retrieved available top-scorer statistics for the 2024/2025 and 2025/2026 seasons using Python Requests and BeautifulSoup.
- **Data preparation:** Combined season CSV files into 473 records, inspected them with Pandas and removed one exact duplicate, leaving 472 records.
- **Database storage:** Imported the cleaned dataset into `kenya_premier_league.db`, table `player_statistics`.
- **SQL querying:** Tested queries for filtering, sorting and limiting results.
- **Dashboard filters and search:** Filter records by season and club and search for players.
- **Overview and table:** Show summary metrics and a player statistics table for the selected records.
- **Visualizations:** Show a Top 5 Goal Scorers chart and a club goal-contribution chart. Club totals are derived only from the collected top-scorer dataset.

## 6. Data Requirements and Sources

**Data fields**

- Player name
- Club
- Goals
- Season
- Source

**Data source**

- **Kenya Football Data:** Source of available Kenyan Premier League top-scorer statistics for 2024/2025 and 2025/2026.

**Data collection and storage**

Python Requests and BeautifulSoup were used to collect the source data. Records for the two seasons were saved as separate CSV files, combined and inspected with Pandas, then cleaned and imported into SQLite. The final database is `kenya_premier_league.db`, with records in `player_statistics`.

## 7. Technology Stack

- **Python:** Data collection, processing and application logic.
- **Requests:** Sending HTTP requests to retrieve source pages.
- **BeautifulSoup:** Parsing retrieved HTML to extract available statistics.
- **Pandas:** Combining, inspecting, cleaning and preparing tabular data.
- **CSV:** Storing the season datasets during data preparation.
- **SQLite:** Storing the cleaned dataset in a local database.
- **SQL:** Filtering, sorting and limiting database query results.
- **Streamlit:** Building the interactive dashboard.
- **Matplotlib:** Creating the goal-scoring visualizations.

## 8. Project Scope

The current implementation covers available top-scorer records from Kenya Football Data for the 2024/2025 and 2025/2026 seasons. It supports collection, cleaning, local database storage, basic SQL queries and dashboard exploration of player and club goal contributions within that dataset.

The dataset does not include all player appearances, minutes played, assists or complete match-by-match records. The dashboard does not provide live match data. Club goal-contribution totals reflect only goals associated with players in the collected top-scorer dataset.

Possible future enhancements include expanding the dataset to additional player statistics or match records, adding more analysis views, and improving data collection and refresh workflows. These are future possibilities and are not part of the current implementation.

## 9. Python Concepts Demonstrated

- **Variables and data types:** Used to work with player names, clubs, seasons and goal values.
- **Control flow:** Used where needed to guide data processing and dashboard behavior.
- **Functions:** Python library and application functions support retrieval, parsing, data preparation and dashboard operations.
- **File handling:** CSV files were used to store and combine collected season data.
- **Data structures and tabular data:** Pandas DataFrames were used to inspect, combine and clean records.
- **Database operations:** SQLite and SQL were used to store records and query them through filtering, sorting and `LIMIT`.

The current project description does not claim implemented object-oriented player classes, relational tables for matches, clubs or seasons, or database update and delete workflows.

## Project Summary

This project collects Kenyan Premier League top-scorer statistics from Kenya Football Data for the 2024/2025 and 2025/2026 seasons using Python Requests and BeautifulSoup. The season data was saved into separate CSV files and combined into 473 records. Pandas inspection found one exact duplicate, which was removed, leaving 472 records.

The cleaned records were imported into the `player_statistics` table in the SQLite database `kenya_premier_league.db`. SQL queries were tested for filtering, sorting and limiting results. A Streamlit dashboard was implemented with season and club filters, player search, overview metrics, a player statistics table, a Top 5 Goal Scorers chart and a club goal-contribution chart created with Matplotlib.

The club chart summarizes goals by players present in the collected top-scorer dataset; it is not a complete league club-goals total. The current scope is limited to available top-scorer data and does not cover all appearances, minutes, assists or live match information. Expanding the dataset and adding further analyses are possible future enhancements.
>>>>>>> 8edbf65f057e8abf699c589f4711035a60b71c24

**General Objective**

To build a Python-based application that collects, cleans, stores and presents Kenyan Premier League top-scorer statistics across the 2024/2025 and 2025/2026 seasons.

**Specific Objectives**

- Collect and organize available top-scorer statistics from Kenya Football Data.
- Inspect the collected records and remove the identified exact duplicate.
- Store the cleaned records in an SQLite database.
- Use SQL to filter and sort records and limit query results.
- Provide an interactive dashboard for exploring player goal statistics by season, club and player search.
- Present key dataset metrics and goal-scoring charts.

## 4. Implemented Solution

The application uses Python Requests and BeautifulSoup to collect top-scorer data from Kenya Football Data for the two seasons. Season data was saved in separate CSV files, then combined into a dataset of 473 records. Pandas inspection identified one exact duplicate; removing it left 472 records.

The cleaned data was imported into the SQLite database `kenya_premier_league.db`, in the `player_statistics` table. SQL queries were tested for filtering, sorting and applying `LIMIT`.

A Streamlit dashboard provides season and club filters, player search, overview metrics and a player statistics table. It also displays a Matplotlib Top 5 Goal Scorers chart and a club goal-contribution chart.

The club chart totals goals recorded for players in the collected top-scorer dataset. These totals do not represent all goals scored by each club in the league.

## 5. Implemented Application Features

- **Data collection:** Retrieved available top-scorer statistics for the 2024/2025 and 2025/2026 seasons using Python Requests and BeautifulSoup.
- **Data preparation:** Combined season CSV files into 473 records, inspected them with Pandas and removed one exact duplicate, leaving 472 records.
- **Database storage:** Imported the cleaned dataset into `kenya_premier_league.db`, table `player_statistics`.
- **SQL querying:** Tested queries for filtering, sorting and limiting results.
- **Dashboard filters and search:** Filter records by season and club and search for players.
- **Overview and table:** Show summary metrics and a player statistics table for the selected records.
- **Visualizations:** Show a Top 5 Goal Scorers chart and a club goal-contribution chart. Club totals are derived only from the collected top-scorer dataset.

## 6. Data Requirements and Sources

**Data fields**

- Player name
- Club
- Goals
- Season
- Source

**Data source**

- **Kenya Football Data:** Source of available Kenyan Premier League top-scorer statistics for 2024/2025 and 2025/2026.

**Data collection and storage**

Python Requests and BeautifulSoup were used to collect the source data. Records for the two seasons were saved as separate CSV files, combined and inspected with Pandas, then cleaned and imported into SQLite. The final database is `kenya_premier_league.db`, with records in `player_statistics`.

## 7. Technology Stack

- **Python:** Data collection, processing and application logic.
- **Requests:** Sending HTTP requests to retrieve source pages.
- **BeautifulSoup:** Parsing retrieved HTML to extract available statistics.
- **Pandas:** Combining, inspecting, cleaning and preparing tabular data.
- **CSV:** Storing the season datasets during data preparation.
- **SQLite:** Storing the cleaned dataset in a local database.
- **SQL:** Filtering, sorting and limiting database query results.
- **Streamlit:** Building the interactive dashboard.
- **Matplotlib:** Creating the goal-scoring visualizations.

## 8. Project Scope

The current implementation covers available top-scorer records from Kenya Football Data for the 2024/2025 and 2025/2026 seasons. It supports collection, cleaning, local database storage, basic SQL queries and dashboard exploration of player and club goal contributions within that dataset.

The dataset does not include all player appearances, minutes played, assists or complete match-by-match records. The dashboard does not provide live match data. Club goal-contribution totals reflect only goals associated with players in the collected top-scorer dataset.

Possible future enhancements include expanding the dataset to additional player statistics or match records, adding more analysis views, and improving data collection and refresh workflows. These are future possibilities and are not part of the current implementation.

## 9. Python Concepts Demonstrated

- **Variables and data types:** Used to work with player names, clubs, seasons and goal values.
- **Control flow:** Used where needed to guide data processing and dashboard behavior.
- **Functions:** Python library and application functions support retrieval, parsing, data preparation and dashboard operations.
- **File handling:** CSV files were used to store and combine collected season data.
- **Data structures and tabular data:** Pandas DataFrames were used to inspect, combine and clean records.
- **Database operations:** SQLite and SQL were used to store records and query them through filtering, sorting and `LIMIT`.

The current project description does not claim implemented object-oriented player classes, relational tables for matches, clubs or seasons, or database update and delete workflows.

## Project Summary

This project collects Kenyan Premier League top-scorer statistics from Kenya Football Data for the 2024/2025 and 2025/2026 seasons using Python Requests and BeautifulSoup. The season data was saved into separate CSV files and combined into 473 records. Pandas inspection found one exact duplicate, which was removed, leaving 472 records.

The cleaned records were imported into the `player_statistics` table in the SQLite database `kenya_premier_league.db`. SQL queries were tested for filtering, sorting and limiting results. A Streamlit dashboard was implemented with season and club filters, player search, overview metrics, a player statistics table, a Top 5 Goal Scorers chart and a club goal-contribution chart created with Matplotlib.

The club chart summarizes goals by players present in the collected top-scorer dataset; it is not a complete league club-goals total. The current scope is limited to available top-scorer data and does not cover all appearances, minutes, assists or live match information. Expanding the dataset and adding further analyses are possible future enhancements.
