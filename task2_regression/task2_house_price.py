# Task 2: House Price Prediction using Linear Regression

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# Step 1: Load the dataset
data = pd.read_csv("kc_house_data.csv")
print("Dataset preview:")
print(data.head())

# Step 2: Check dataset info
print("\nDataset info:")
print(data.info())

# Step 3: Check for missing values
print("\nMissing values in each column:")
print(data.isnull().sum())

# Step 4: Handle missing values (if any)
data = data.ffill()  # forward-fill missing values

# Step 5: Drop unnecessary columns
data = data.drop(['id', 'date'], axis=1, errors='ignore')

# Step 6: Features and target
X = data.drop('price', axis=1)
y = data['price']

# Step 7: Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Step 8: Train Linear Regression model
model = LinearRegression()
model.fit(X_train, y_train)

# Step 9: Predict on test data
y_pred = model.predict(X_test)

# Step 10: Evaluate the model
r2 = r2_score(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)

print("\nModel Evaluation:")
print("R² Score:", r2)
print("Root Mean Squared Error:", rmse)

# Step 11: Visualize Actual vs Predicted Prices
plt.figure(figsize=(8,6))
plt.scatter(y_test, y_pred, alpha=0.5)
plt.xlabel("Actual Prices")
plt.ylabel("Predicted Prices")
plt.title("Actual vs Predicted House Prices")
plt.show()

# Step 12: Optional - Correlation heatmap
plt.figure(figsize=(12,8))
sns.heatmap(data.corr(), annot=True, fmt=".2f", cmap='coolwarm')
plt.title("Feature Correlation Heatmap")
plt.show()
