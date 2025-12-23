from flask import Flask, render_template, request
import joblib
import pandas as pd

app = Flask(__name__)

# Load trained model
model = joblib.load("carbon_model.pkl")

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        travel = float(request.form["travel"])
        electricity = float(request.form["electricity"])
        food = int(request.form["food"])

        # Create DataFrame with feature names
        input_df = pd.DataFrame(
            [[travel, electricity, food]],
            columns=["travel_km", "electricity_kwh", "food_type"]
        )

        carbon = model.predict(input_df)[0]

        return render_template(
            "result.html",
            carbon=round(carbon, 2)
        )

    return render_template("index.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
