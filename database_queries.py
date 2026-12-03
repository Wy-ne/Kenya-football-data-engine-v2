import sqlite3
from pathlib import Path

# Connect to the database
db_path = Path(__file__).with_name("kenya_premier_league.db")
connection = sqlite3.connect(db_path)

# Create a cursor
cursor = connection.cursor()

# 1. Retrieve all records
def show_all_records():
    cursor.execute("SELECT * FROM player_statistics")
    records = cursor.fetchall()

    print("\nALL PLAYER RECORDS")
    print("Total records:", len(records))

    for record in records:
        print(record)

# 2. Filter records by season
def filter_by_season():
    cursor.execute("""
    SELECT *
    FROM player_statistics
    WHERE season = ?
    """, ("2025/2026",))
    records = cursor.fetchall()
    
    print("\n2025/2026 SEASON RECORDS")
    print("Total records:", len(records))
    
    for record in records:
        print(record)

# 3. Retrieve distinct seasons
def show_seasons():
    cursor.execute("""
    SELECT DISTINCT season
    FROM player_statistics
    ORDER BY season
    """)
    seasons = cursor.fetchall()

    print("\nAVAILABLE SEASONS")
    for season in seasons:
        print(season[0])

# 4. Filter by club and season
def filter_by_club_and_season():
    cursor.execute("""
    SELECT *
    FROM player_statistics
    WHERE club = ?
    AND season = ?
    """, ("Gor Mahia", "2025/2026"))
    records = cursor.fetchall()

    print("\nGOR MAHIA - 2025/2026")
    for record in records:
        print(record)

# 5. Sort players from highest to lowest goals
def sort_descending():
    cursor.execute("""
    SELECT * 
    FROM player_statistics
    WHERE season = ?
    ORDER BY goals DESC
    """, ("2025/2026",))
    records = cursor.fetchall()

    print("\nPLAYERS SORTED BY GOALS - HIGHEST FIRST")
    for record in records:
        print(record)

# 6. Sort players from lowest to highest goals
def sort_ascending():
    cursor.execute("""
    SELECT *
    FROM player_statistics
    WHERE season = ?
    ORDER BY goals ASC
    """, ("2025/2026",))
    records = cursor.fetchall()

    print("\nPLAYERS SORTED BY GOALS - LOWEST FIRST")
    for record in records:
        print(record)

# 7. Combine filtering, sorting and limiting 
def show_top_five():
    cursor.execute("""
    SELECT * 
    FROM player_statistics
    WHERE season = ?
    ORDER BY goals DESC
    LIMIT 5
    """, ("2025/2026",))
    records = cursor.fetchall()

    print("\nTOP FIVE GOALSCORERS - 2025/2026")
    for record in records:
        print(record)

# Run ONE function at a time
if __name__ == "__main__":
    sort_ascending() # When I want to test a different query, simply change the function call here

    connection.close()
