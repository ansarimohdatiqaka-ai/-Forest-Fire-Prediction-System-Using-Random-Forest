import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Load Dataset
df = pd.read_csv("forestfires.csv")

# Convert month and day to numeric
df["month"] = df["month"].astype("category").cat.codes
df["day"] = df["day"].astype("category").cat.codes

# Create target column
df["Fire"] = (df["area"] > 0).astype(int)

# Features
X = df.drop(["area", "Fire"], axis=1)

# Target
y = df["Fire"]

# Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2
)

# Random Forest Model
model = RandomForestClassifier(
    n_estimators=100
)

model.fit(X_train, y_train)

# Prediction
y_pred = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, y_pred)

print("Forest Fire Prediction System")
print("Accuracy:", round(accuracy * 100, 2), "%")

import random

temperature = random.randint(15, 40)
humidity = random.randint(20, 100)
wind = random.randint(1, 15)
rain = round(random.uniform(0, 5), 2)

print("Temperature:", temperature)
print("Humidity:", humidity)
print("Wind:", wind)
print("Rain:", rain)

sample = X.sample(1)

prediction = model.predict(sample)

if prediction[0] == 1:
    print("🔥 Forest Fire Likely")
else:
    print("🌳 No Forest Fire")