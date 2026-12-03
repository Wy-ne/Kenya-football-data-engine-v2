import pandas as pd

# Load the combined dataset
df = pd.read_csv("kenya_premier_league_combined.csv") # pd.read_csv() reads my CSV file into a DataFrame

# Display the first five records
print("First five records of the combined dataset:")
print(df.head()) # df.head() displays the first five records of the DataFrame, allowing me to quickly inspect the data and verify that it has been loaded correctly.

# Display the dataset dimensions
print("Dataset shape:", df.shape) # df.shape returns the number of rows and columns in the DataFrame, which helps me understand the size of the dataset

# Display column names
print("Column names:", df.columns.tolist())

# Display information about the dataset
print("\nDataset information:")
print(df.info()) # df.info() provides a concise summary of the DataFrame, including the number of non-null entries and data types for each column

# Check for exact dupicate records
print("Duplicate records:", df.duplicated().sum()) # df.duplicated() checks whether a row is an exact repeat of an earlier row, .sum() counts how many repeated rows it finds.

# Check for duplicate player name
print("Duplicate player names:")
print(df[df.duplicated(subset=['player_name'], keep=False)].to_string(index=False)) # duplicated(keep=False) identifies both occurences of the repeated record, rather than just the second one, and .to_string(index=False) displays the complete rows without shortening the columns.

cleaned_df = df.drop_duplicates() # cleaned_df stores the result without those repeated rows, and .drop_duplicates() removes repeated rows where all column values match
print("Cleaned dataset shape:", cleaned_df.shape) # Print the shape of the cleaned dataset to see how many records remain after removing duplicates

cleaned_df.to_csv("kenya_premier_league_cleaned.csv", index=False) # index=False prevents Pandas from adding an unnecessary row-number column to my CSV
print("Cleaned dataset saved successfully!") # Print a message indicating that the cleaned dataset has been saved successfully 
