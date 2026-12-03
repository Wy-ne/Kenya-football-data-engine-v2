import sqlite3
from pathlib import Path

# Connect to the database in the same folder as this script
db_path = Path(__file__).with_name("kenya_premier_league.db")
connection = sqlite3.connect(db_path)

# Create a cursor
cursor = connection.cursor()


# Retrieve all the records
cursor.execute("SELECT * FROM player_statistics")

# Fetch all retrieved records
records = cursor.fetchall()

# Display the number of records
print("Total records:", len(records))

# Retrieving records for the 2025/2026 season
cursor.execute("""
SELECT *
FROM player_statistics
WHERE season = ?
""", ("2025/2026",))

records = cursor.fetchall()
print("2025/2026 season records:", len(records))

for record in records:
    print(record)

cursor.execute("SELECT DISTINCT season FROM player_statistics")
for row in cursor.fetchall():
    print(repr(row[0]))

# Filtering using two conditions: players representing Gor Mahia from the 2025/2026 season
cursor.execute("""
SELECT *
FROM player_statistics
WHERE club = ?
AND season = ?
""", ("Gor Mahia", "2025/2026"))

records = cursor.fetchall()

# Sorting players by goals (ORDER BY) from largest to smallest
cursor.execute("""
SELECT *
FROM player_statistics
WHERE season = ?
ORDER BY goals DESC
""", ("2025/2026",))

records = cursor.fetchall()

for record in records:
    print(record)

# Sorting players by goals (ORDER BY) from smallest to largest
cursor.execute("""
SELECT *
FROM player_statistics
WHERE season = ?
ORDER BY goals ASC
""", ("2025/2026",))

records = cursor.fetchall()

for record in records:
    print(record)

# Combine filtering, sorting and limiting
cursor.execute("""
SELECT *
FROM player_statistics
WHERE season = ?
ORDER BY goals DESC
LIMIT 5
""", ("2025/2026",))

records = cursor.fetchall()

for record in records:
    print(record)

# Close connection
connection.close()
