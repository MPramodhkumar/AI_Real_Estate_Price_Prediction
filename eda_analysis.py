import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
data = pd.read_csv("data/housing_cleaned.csv")

# House price distribution
plt.figure(figsize=(8,5))
sns.histplot(data["median_house_value"], bins=50)
plt.title("House Price Distribution")
plt.xlabel("House Price")
plt.ylabel("Count")
plt.show()

# Correlation heatmap
plt.figure(figsize=(10,7))
sns.heatmap(data.corr(), annot=True, cmap="coolwarm")
plt.title("Feature Correlation Heatmap")
plt.show()