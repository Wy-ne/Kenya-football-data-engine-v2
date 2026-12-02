# Kenya-football-data-engine-v2
## Project End of Module capstone
## 1. Project Title: Kenyan Premier League Player Performance Tracking and Analytics System

## 2. Problem Statement
Football statistics from the Kenyan Premier League are often scattered across different sources and are not always maintained in a consistent, centralized format. This makes it difficult to collect, organize and track individual player performance metrics across multiple seasons.

This problem affects football scouts, club analysts, coaches, Football Kenya Federation (FKF) administrators and sports journalists who rely on accurate historical statistics to evaluate players, identify emerging talent and analyze team and individual performances.

Addressing this is important because organized and reliable football data can support better scouting decisions, performance analysis and informed football management.

This project proposes to develop a Python-based Kenyan Premier League Player Performance Tracking and Analytics system. The application will collect, clean, organize and store player statistics in a relational database allowing users to retrieve and analyze player performance across multiple seasons.

## 3. Project Objectives
**General Objective**
To develop a Python-based application for collecting, managing and analyzing Kenyan Premier League player performance statistics across multiple seasons.

**Specific Objectives**
- To collect and organize Kenyan Premier League statistics from available data sources.
- To implement data cleaning and validation techniques to improve data accuracy and consistency.
- To design and implement a relational database for storing player, club, match and season records.
- To develop functionalities that allow users to search, retrieve and compare player performance statistics across multiple seasons.
- To create an interactive dashboard for presenting player statistics and performance insights using data visualizations.

## 4. Proposed Solution
The proposed solution is a Python-based application that will collect, process, organize, and analyze Kenyan Premier League player performance statistics.

The application will use Python and Pandas to clean and process the collected data, SQLite to store and manage the records, and Streamlit to provide an interactive interface where users can search, retrieve, compare, and analyze player goal-scoring performance across different seasons.

## 5. Proposed Application Functionalities
- Player Data Management - Store and manage player names, clubs, goals scored, seasons, and data sources.
- Data Cleaning and Validation - Identify and handle missing values, duplicate records, and inconsistent data
- Performance Tracking - Track and display player goals across the 2024/2025 and 2025/2026 seasons.
- Player Search - Allow users to search for players and retrieve their goal-scoring statistics.
- Player Comparison - Compare players based on their goal-scoring performance.
- Data Visualization - Display player statistics through charts and dashboards to make comparisons and trends easier to understand.

## 6. Data Requirements and Sources
**Data requirements**
- Player: player name
- Club: name of club the player represents
- Performance: number of goals scored
- Season: football season in which the goals were scored
- Source: website from which the record was collected
**Data Sources**
- Kenya Football Data: Primary data source used to collect Kenyan Premier League Top Scorers statistics for the 2024/2025 and 2025/2026 seasons.
- CSV files: Used to organize and import the collected player statistics into Python application

**Data Collection and Storage**
Player statistics are collected from the Kenya Football Data and initially organized using Google Sheets. The collected records will be exported into CSV format, cleaned and processed using Python and Pandas, and stored in an SQLite relational database.

## 7. Proposed Technology Stack
- Python - Is the main programming language for application development, data processing and business logic.
- StreamIit - Building an interactive web application and dashboard.
- SQLite - Creating and managing a relational database for storing football records.
- Pandas - Loading, cleaning, manipulating and analyzing football datasets.
- SQL - Querying, inserting, updating and retrieving records from the database.
- Matplotlib - Creating charts and visualizations to present player performance statistics.
- Git and GitHub - Version control and managing the project's source code.

## 8. Project Scope
The initial version of the application will focus on Kenyan Premier League Top Scorers statistics from the 2024/2025 and 2025/2026 seasons. The available dataset will contain player names, clubs, goals scored, seasons, and data sources.

The project will focus on collecting, cleaning, storing, retrieving, comparing, and visualizing player goal-scoring statistics.

The initial version will not include live match updates, automated web scraping, machine learning predictions, video analysis, or financial and transfer data.

  ## 9. Python Concepts to Demonstrate
**Variables, Data Types and Control Flow**
- Used to store player information and statistics, while conditional statements and loops will control program execution and data processing.

**Data Structures**
- Lists: Storing collections of player records.
- Tuples: Representing fixed information such as match results.
- Dictionaries: Organizing individual player information and statistics.
- Sets: Identifying unique players, clubs and seasons.

**Functions**
- User-defined functions will perform reusable operations such as searching for players, calculating statistics, comparing performances and validating data.

**Object-Oriented Programming (OOP)**
- User-defined class will represent football entities such as players, allowing the application to organize related data and operations using objects.

**File Handling**
- Used to read, import and process football datasets from CSV files and export processed records when necessary.

**Exception Handling and Input Validation**
- Used to handle errors, validate user inputs, manage missing files and prevent invalid data from being stored in the database.

**Database Operations**
- SQL and SQLite will be used to create database tables, insert, retrieve, update and delete football records, and query player performance statistics across multiple seasons.

## Project Summary
  "During the initial development of my project, I focused on collecting and preparing Kenya Premier League player performance data for the 2024/2025 and 2025/2026 seasons.

I used Python Requests and BeautifulSoup to extract player statistics from Kenya Football Data. I then exported the extracted information into separate CSV files for each season.

After that, I developed a Python script to combine both files into a single dataset containing 473 records. I introduced Pandas to inspect the dataset, understand its structure, check for missing values and identify duplicate records.

During the cleaning process, I discovered one exact duplicate record, which I planned to remove using Pandas' drop_duplicates() method. This would leave us with 472 unique records.

The next stage is to store the cleaned data in an SQLite database and use it to perform player performance analysis."
