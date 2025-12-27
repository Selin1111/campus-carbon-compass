import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score

# Load dataset
data = pd.read_csv("carbon_data.csv")

# Features and target
X = data[["travel_km", "electricity_kwh", "food_type"]]
y = data["carbon_kg"]

# Train-test split (80% train, 20% test)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Load trained model
model = joblib.load("carbon_model.pkl")

# Predictions
y_pred = model.predict(X_test)

# Evaluation metrics
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("📊 MODEL EVALUATION RESULTS")
print(f"Mean Absolute Error (MAE): {mae:.2f} kg CO₂/day")
print(f"R² Score: {r2:.2f}")
