import pandas as pd

#Load Dataset

df = pd.read_csv("data/Superstore.csv", encoding='ISO-8859-1')

print("Original Shape: ", df.shape)

#Checking Missing Values

print(df.isnull().sum())

#Removing Missing Values

print(df.dropna(inplace=True))

#Remove Duplicates

df.drop_duplicates(inplace=True)

#Convert date columns

df['Order Date'] = pd.to_datetime(df['Order Date'])

print("Cleaned Shape: ", df.shape)

#Save Cleaned Dataset

df.to_csv("data/Cleaned_Superstore.csv", index=False)

print("Data Cleaning Complete")