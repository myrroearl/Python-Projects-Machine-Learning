import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

data = pd.read_csv("CarSales\car data.csv")


# MGA PYTHON COMMANDS ABOUT SA DATA SET
print("DATASET")
print()
print("DIMENSION : ", data.shape)
print()
print(data.head(1))
print()
print()
print("STATISTICS DATA")
print(data.describe())
print()
print("SUMMARY: ")
print(data.groupby("Car_Name").size())
print()
print()
print("INFO: ")
print(data.info())
print()

data = pd.get_dummies(data, columns=["Fuel_Type", "Selling_type", "Transmission"], drop_first=True)
X = data.drop(columns=["Car_Name", "Selling_Price"])
y = data["Selling_Price"]

# Split yung data into training and testing sets (80% training, 20% testing)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Random Forest yung ginamit as data model 
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Genereate ng predictions sa data set
y_pred = model.predict(X_test)

# Calculate yung mga evaluation metrics about sa model
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)

# DISPLAY YUNG MGA EVALUATION METRICS
print("Mean Absolute Error:", mae)
print("Mean Squared Error:", mse)
print("Root Mean Squared Error:", rmse)
print("R-squared (R2) Score:", r2)
print()

results = pd.DataFrame({'Actual Prices': y_test, 'Predicted Prices': y_pred})
print(results)


#VISUALIZATIONS
plt.scatter(y_test, y_pred)
plt.xlabel("Actual Prices")
plt.ylabel("Predicted Prices")
plt.title("Actual vs. Predicted Prices")
plt.show()


feature_importances = model.feature_importances_
feature_names = X.columns

plt.figure(figsize=(10, 6))
plt.barh(feature_names, feature_importances)
plt.xlabel('Feature Importance')
plt.title('Feature Importance Plot')
plt.show()

residuals = y_test - y_pred

plt.figure(figsize=(8, 6))
plt.scatter(y_pred, residuals)
plt.axhline(y=0, color='red', linestyle='--')
plt.xlabel('Predicted Prices')
plt.ylabel('Residuals')
plt.title('Residual Plot')
plt.show()

errors = y_test - y_pred

plt.figure(figsize=(8, 6))
plt.hist(errors, bins=20)
plt.xlabel('Errors')
plt.ylabel('Frequency')
plt.title('Distribution of Errors')
plt.show()


print(X_train)