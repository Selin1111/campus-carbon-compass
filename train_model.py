import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import joblib

# Load dataset
df = pd.read_csv("carbon_data.csv")

# Features (inputs)
X = df[["travel_km", "electricity_kwh", "food_type"]]

# Target (output)
y = df["carbon_kg"]

# Split data into training & testing
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Save trained model
joblib.dump(model, "carbon_model.pkl")

print("Model trained and saved successfully!")
