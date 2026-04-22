import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression, Ridge, Lasso, ElasticNet
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.svm import SVR
from sklearn.metrics import mean_squared_error, r2_score
import matplotlib.pyplot as plt

# Load data
data = pd.read_csv('SalesPrediction\Advertising.csv')

print("DATASET")
print()
print("DIMENSION : ", data.shape)
print()
print(data.head(0))
print()
print()
print("STATISTICS DATA")
print(data.describe())
print()
print("SUMMARY: ")
print(data.groupby("Sales").size())
print()
# Define features and target variable
X = data[['TV', 'Radio', 'Newspaper']] 
y = data['Sales'] 

fig, axs = plt.subplots(1, 3, figsize=(15, 5))

for i, col in enumerate(X.columns):
    axs[i].scatter(data[col], y)
    axs[i].set_xlabel(col)
    axs[i].set_ylabel('Sales')
    axs[i].set_title(f'{col} vs. Sales')

plt.tight_layout()
plt.show()


# Splitting the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Creating a list of models for spot checking
models = [
    ('Linear Regression', LinearRegression()),
    ('Ridge Regression', Ridge()),
    ('Lasso Regression', Lasso()),
    ('ElasticNet', ElasticNet()),
    ('Decision Tree', DecisionTreeRegressor()),
    ('Random Forest', RandomForestRegressor()),
    ('Support Vector Machine', SVR())
]

# Spot check each model
for name, model in models:
    # Training the model
    model.fit(X_train, y_train)
    
    # Making predictions
    y_pred = model.predict(X_test)
    
    # Calculate metrics
    mse = mean_squared_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)
    
    # Printing the results
    print(f"Model: {name}")
    print("Mean Squared Error:", mse)
    print("R-squared:", r2)
    print("=============================")
    print()

    # Plotting Actual vs. Predicted Sales for each model
    plt.figure()
    plt.scatter(y_test, y_pred)
    plt.xlabel("Actual Sales")
    plt.ylabel("Predicted Sales")
    plt.title(f"Actual vs. Predicted Sales ({name})")
    plt.show()

print("Predicted Sales:")
print(y_pred)

plt.scatter(y_test, y_pred)
plt.xlabel("Actual Sales")
plt.ylabel("Predicted Sales")
plt.title("Actual vs. Predicted Sales")
plt.show()
