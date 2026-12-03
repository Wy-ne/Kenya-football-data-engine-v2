import sqlite3  # sqlite3 allows Python to create, connect to and interact with an SQLite database
import pandas as pd # pandas allows us to read the cleaned CSV file and prepare its records for insertion into the database

# Connect to the SQLite database (or create it if it doesn't exist)
connection = sqlite3.connect("kenya_premier_league.db") #sqlite3.connect() establishes a connection to the database

# Create the database table
cursor = connection.cursor() # cursor() creates a cursor object that allows us to execute SQL commands and queries on the database

cursor.execute("""
CREATE TABLE IF NOT EXISTS player_statistics (
    id INTEGER PRIMARY KEY AUTOINCREMENT, 
    player_name TEXT NOT NULL, 
    club TEXT NOT NULL, 
    goals INTEGER NOT NULL, 
    season TEXT NOT NULL, 
    source TEXT  
)
""")

# Save changes
connection.commit()

# Close connection
connection.close()

print("Database and table created successfully!")


