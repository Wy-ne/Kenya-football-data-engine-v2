import pandas as pd

df = pd.read_csv("kenya_premier_league_cleaned.csv")

print(df.head())
print("Dataset shape:", df.shape)

import sqlite3

connection = sqlite3.connect("kenya_premier_league.db")

df.to_sql(
    "player_statistics",
    connection,
    if_exists="append",
    index=False
)
# ----------------------------------------------------------------------------------
# player-statistics - The table receiving the records
# connection - The database connection
# if_exists="append" - Adds records to the existing table
# index=False - Prevents Pandas from inserting its DataFrame index as an extra column
# -----------------------------------------------------------------------------------

connection.close()
print("Records imported successfully!")