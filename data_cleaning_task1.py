import pandas as pd

original_df = pd.read_csv("C:/Users/Vaibhav/OneDrive/Documents/Elevate Labs  Internship/Task 1/dataset/netflix_titles.csv")

print("Original Dataframe: ")
print(original_df.head())
print("\nShape of dataset:", original_df.shape)
print(original_df.info())


# Creating a copy
df = original_df.copy()

print("\nMissing Values:")
print(df.isnull().sum())

duplicates = df.duplicated().sum()
if(duplicates == 0):
    print("\nNo dulicates found!")
else:
    print(f"\nFound {duplicates} duplicate rows. Removing them...")
    df.drop_duplicates(inplace = True)
    print("Duplicates removed!")

print("\nHandiling Missing Values:")
for col in ['director','cast','country','rating']:
    df[col] = df[col].fillna("Unknown")

df['date_added'] = df['date_added'].fillna("Unknown")
df['duration'] = df["duration"].fillna("Unknown")

print("\nAfter Handiling:")
print(df.isnull().sum())

# Standaring Text
df['type'] = df['type'].str.strip().str.title()
df['country'] = df['country'].str.strip().str.title()
df['rating'] = df['rating'].str.strip().str.upper()

# Cleaning Columns
df.columns = df.columns.str.lower().str.replace(' ','_')

# converting data format
df['date_added'] = pd.to_datetime(df['date_added'],errors='coerce',format='%B %d, %Y')

# fixing date formats
df['release_year'] = df['release_year'].astype(int)

print("\nAfter Cleaning:")
print(df.info())
print(df.isnull().sum())

print("\nSample Data after cleaning: ")
print(df.head(10))

print("\nNumber of Movies vs TV Shows:")
print(df['type'].value_counts())

print("\nTop 5 Countries with Most Titles:")
print(df['country'].value_counts().head(5))

output_path = "C:/Users/Vaibhav/OneDrive/Documents/Elevate Labs  Internship/Task 1/dataset/netflix_titles_cleaned.csv"
df.to_csv(output_path, index = False)
print(f"\nData is Cleaned successfully and saved as {output_path}")