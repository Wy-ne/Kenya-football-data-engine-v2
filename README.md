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
This project proposes to develop a Python-based Kenyan Premier League Player Performance Tracking and Analytics System. The application will provide a centralized platform for collecting, cleaning, storing and analyzing football player statistics across multiple seasons.

The system will use a relational database to organize information about players, clubs, matches, seasons and player performance metrics. The intended users include football scouts, club analysts, coaches, FKF administrators and sports journalists who require organized football statistics for player evaluation and performance analysis.

Through an interactive application, users will be able to search for players, retrieve historical statistics, compare player performances across seasons and view statistical insights through data visualizations. The proposed solution aims to reduce data fragmentation, improve access to historical football records and support data-driven football analysis.

## 5. Proposed Application Functionalities
- Player Data Management - Allow users to add, view, update and manage football player records.
- Data Validation and Cleaning - Identify missing, inconsistent and duplicate records to improve data quality.
- Player Performance Tracking - Store and retrieve player statistics across different seasons.
- Player Search and Comparison - Allow users to search for players and compare their performance metrics.
- Performance Dashboard - Display player statistics and performance insights using interactive charts and visualizations.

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
**In Scope**
- Collecting and importing Kenyan Premier League player statistics from available data sources.
- Cleaning and validating football datasets to improve data accuracy and consistency.
- Managing player, club, match and season records.
- Storing football statistics in a relational database.
- Searching for players and retrieving their historical performance records.
- Displaying player statistics and performance insights through an interactive StreamIit dashboard.

**Out of Scope**
This project will not cover the following areas:
- Live match updates and real-time score tracking.
- Predicting future player performance using machine learning.
- Video analysis and automated player tracking.
- Managing club finances, transfers and player contracts.
- Automated data collection from every football website.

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
