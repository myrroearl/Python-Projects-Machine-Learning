import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

car_data = pd.read_csv("CarSales\car data.csv")


car_data = pd.get_dummies(car_data, columns=["Fuel_Type", "Selling_type", "Transmission"], drop_first=True)
X_data = car_data.drop(columns=["Car_Name", "Selling_Price"])
y_data = car_data["Selling_Price"]


X_train, X_test, y_train, y_test = train_test_split(X_data, y_data, test_size=0.2, random_state=42)

model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

y_predictions = model.predict(X_test)

mean_absolute_error_val = mean_absolute_error(y_test, y_predictions)
mean_squared_error_val = mean_squared_error(y_test, y_predictions)
root_mean_squared_error_val = np.sqrt(mean_squared_error_val)
r_squared_val = r2_score(y_test, y_predictions)

print("Mean Absolute Error:", mean_absolute_error_val)
print("Mean Squared Error:", mean_squared_error_val)
print("Root Mean Squared Error:", root_mean_squared_error_val)
print("R-squared (R2) Score:", r_squared_val)
print()

results_df = pd.DataFrame({'Actual Prices': y_test, 'Predicted Prices': y_predictions})
print(results_df)


feature_importances = model.feature_importances_
feature_names = X_data.columns

residuals = y_test - y_predictions

errors = y_test - y_predictions

plt.scatter(y_test, y_predictions, color='orange') 
plt.xlabel("Actual Prices")
plt.ylabel("Predicted Prices")
plt.title("Actual vs. Predicted Prices")
plt.show()


plt.figure(figsize=(10, 6))
plt.barh(feature_names, feature_importances, color='green') 
plt.xlabel('Feature Importance')
plt.title('Feature Importance Plot')
plt.show()

plt.figure(figsize=(8, 6))
plt.scatter(y_predictions, residuals, color='purple')  
plt.axhline(y=0, color='red', linestyle='--')
plt.xlabel('Predicted Prices')
plt.ylabel('Residuals')
plt.title('Residual Plot')
plt.show()

plt.figure(figsize=(8, 6))
plt.hist(errors, bins=20, color='skyblue')  
plt.xlabel('Errors')
plt.ylabel('Frequency')
plt.title('Distribution of Errors')
plt.show()

print("DIMENSION OF DATA: ", car_data.shape)
print()
print(car_data.head(1))
print()
print()
print("STATISTICAL SUMMARY")
print(car_data.describe())
print()
print("CAR NAME COUNTS: ")
print(car_data.groupby("Selling_Price").size())
print()
print()
print("INFORMATION SUMMARY: ")
print(car_data.info())
print()