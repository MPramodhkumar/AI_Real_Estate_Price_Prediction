import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

# Load cleaned dataset
data = pd.read_csv("data/housing_cleaned.csv")

# Convert categorical column to numbers
data = pd.get_dummies(data, columns=["ocean_proximity"])

# Features and target
X = data.drop("median_house_value", axis=1)
y = data["median_house_value"]

# Train test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Predict
predictions = model.predict(X_test)

# Evaluate model
mae = mean_absolute_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

print("Model Training Completed")
print("Mean Absolute Error:", mae)
print("R2 Score:", r2)




import pickle

# Save model
pickle.dump(model, open("model/house_price_model.pkl", "wb"))

print("Model saved successfully!")