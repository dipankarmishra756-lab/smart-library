import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

# Load dataset
file_path = "Library_Dataset.csv.xls"

try:
    df = pd.read_csv(file_path)
except:
    df = pd.read_excel(file_path)

print("Dataset Loaded Successfully!")
print(df.shape)

# Features
features = [
    "Books_Viewed",
    "Books_Borrowed",
    "Popularity_Score",
    "Predictive_Demand_Index"
]

X = df[features]

# Target
y = df["Future_Demand"]

# Train/Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Prediction
pred = model.predict(X_test)

print("\nModel Trained Successfully")

print("Mean Absolute Error:", round(mean_absolute_error(y_test, pred),2))

print("\nSample Predictions\n")

result = pd.DataFrame({
    "Actual": y_test.values[:10],
    "Predicted": pred[:10]
})

print(result)