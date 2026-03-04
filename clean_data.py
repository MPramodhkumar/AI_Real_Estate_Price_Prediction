import pandas as pd

# Load dataset
data = pd.read_csv("data/housing.csv")

# Check missing values before cleaning
print("Missing values before cleaning:")
print(data.isnull().sum())

# Replace missing values with median
data["total_bedrooms"].fillna(data["total_bedrooms"].median(), inplace=True)

# Check again
print("\nMissing values after cleaning:")
print(data.isnull().sum())

# Save cleaned dataset
data.to_csv("data/housing_cleaned.csv", index=False)

print("\nCleaned dataset saved successfully!")