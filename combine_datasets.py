import csv
'''
input_files = [
    "kenya_premier_league_2024_2025.csv",
    "kenya_premier_league_2025_2026.csv"
]

output_file = "kenya_premier_league_combined.csv"

fieldnames = ["player_name", "club", "goals", "season", "source"]
total_records = 0

with open(output_file, "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader() # writer.header() writes the header row to the output CSV file and is used before the loop to ensure the column headings are written only once at the top of the file and not repeated when I move from one sesason's file to the next

    for filename in input_files:
        with open(filename, "r", newline="", encoding="utf-8-sig") as input_file:
            reader = csv.DictReader(input_file)

            for player in reader:
                writer.writerow(player) # writer.writerow(player) writes each player's record to the output CSV file and is used inside the Loop to ensure that all player records from each input file are written to the combined input file
                total_records += 1 # total_records += 1 increments the total_records counter by 1 for each player record written to the output CSV file and is used to keep track of the total number of player records processed across all input files
print("Combined records:", total_records) # Print the total number of player records combined from all input files
print("Combined dataset saved successfully!") # Print a message indicating that the combined dataset has been saved successfully
'''
input_files = [
    "kenya_premier_league_2024_2025.csv",
    "kenya_premier_league_2025_2026.csv"
]

for filename in input_files:
    with open(filename, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        records = list(reader)

        print(filename)
        print("Records:", len(records))