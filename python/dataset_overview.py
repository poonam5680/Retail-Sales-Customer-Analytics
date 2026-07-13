import pandas as pd

df = pd.read_csv('data/raw/SampleSuperstore.csv',encoding='latin1')

print(df.head(5))    # get the first 5 rows of the DataFrame
print(df.shape)         # get the shape of the DataFrame
print(df.columns)      # get the column names
print(df.dtypes)       # get the data types of each column

print(df.sample(10))    # get a random sample of 10 rows from the DataFrame

print(df.info())        # get a concise summary of the DataFrame

print(df.describe())    # get summary statistics of the DataFrame
