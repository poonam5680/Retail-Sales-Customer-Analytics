import pandas as pd 

df = pd.read_csv("data/raw/SampleSuperstore.csv",encoding="latin1")

#check duplicates 
print(df.duplicated().sum())

#remove duplicates
df = df.drop_duplicates()

# Handle Missing Values

print(df.isnull().sum()) #check missing values 

'''
# Use this only if very few rows contain missing values
df = df.dropna()

# Fill missing values 
# with mean or median for numerical columns
df['ColumnName'] = df['ColumnName'].fillna(df['ColumnName'].mean())

# for text columns
df['TextColumn'] = df['TextColumn'].fillna("Unknown")

# replace values
df['ColumnName'] = df['ColumnName'].replace({"OldValue": "NewValue"}) '''

# convert data types
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])

df['State'] = df['State'].str.title()

#converting all columns name to snake_case
df.columns = (df.columns.str.strip().str.lower().str.replace(' ', '_').str.replace('-', '_'))

# remove extra space from the text
text_columns = df.select_dtypes(include=['object','string']).columns
for col in text_columns:
    df[col] = df[col].str.strip()


# Save the cleaned data to a new CSV file
df.to_csv("data/processed/Superstore_Cleaned.csv", index=False)