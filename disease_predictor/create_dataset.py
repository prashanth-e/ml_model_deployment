import pandas as pd
import random

# Generate sample data
diseases = ["flu", "cold", "covid"]
data = []

for _ in range(300):
    fever = random.randint(0, 1)
    cough = random.randint(0, 1)
    fatigue = random.randint(0, 1)
    headache = random.randint(0, 1)
    age = random.randint(10, 80)

    # Simple rule to assign disease (for demo)
    if fever and cough and fatigue:
        disease = "covid"
    elif fever and headache:
        disease = "flu"
    else:
        disease = "cold"

    data.append([fever, cough, fatigue, headache, age, disease])

# Create DataFrame
df = pd.DataFrame(data, columns=["fever", "cough", "fatigue", "headache", "age", "disease"])

# Save CSV
df.to_csv("disease_predictor.csv", index=False)
