import pandas as pd

data = pd.read_csv("data/housing.csv")

print("First 5 rows")
print(data.head())

print("\nDataset Information")
print(data.info())

print("\nMissing Values")
print(data.isnull().sum())