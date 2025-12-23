import pandas as pd
import random

data = []

for _ in range(200):
    travel = random.randint(0, 40)
    electricity = round(random.uniform(1, 10), 1)
    food = random.choice([0, 1])

    food_emission = 1.5 if food == 0 else 3.5
    carbon = (travel * 0.21) + (electricity * 0.82) + food_emission

    data.append([travel, electricity, food, round(carbon, 2)])

df = pd.DataFrame(
    data,
    columns=["travel_km", "electricity_kwh", "food_type", "carbon_kg"]
)

df.to_csv("carbon_data.csv", index=False)
print("Dataset created successfully!")
