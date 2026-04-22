import numpy as np
import pandas as pd

tips_data = pd.read_csv('KatWaiterTip/tips.csv')

print("COLUMNS IN DATA SET: ")
columns_to_encode = ['sex', 'smoker', 'day', 'time']  
for col in columns_to_encode:
    print(tips_data[col].unique())

from sklearn.preprocessing import LabelEncoder
label_encoder = LabelEncoder()
for col in columns_to_encode:
    tips_data[col] = label_encoder.fit_transform(tips_data[col])

tips_data.head()

import seaborn as sns


X, y = tips_data.drop('tip', axis=1), tips_data['tip']
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

from sklearn.linear_model import LinearRegression

linear_reg = LinearRegression()
linear_reg.fit(X_train, y_train)

import matplotlib.pyplot as plt

plt.figure(figsize=(10, 8))
corr = tips_data.corr()
sns.heatmap(corr, annot=True, cmap='YlGnBu', fmt='.2f') 
plt.title('Correlation Matrix')
plt.show()


sns.pairplot(tips_data)

plt.figure(figsize=(8, 6))
plt.scatter(y_test, linear_reg.predict(X_test), color='orange') 
plt.plot([0, 10], [0, 10], '--k')  
plt.title('Actual vs. Predicted Values')
plt.xlabel('Actual Values')
plt.ylabel('Predicted Values')
plt.show()

plt.figure(figsize=(8, 6))
sns.histplot(tips_data['tip'], kde=True, bins=30, color='purple')
plt.title('Distribution of Tips')
plt.xlabel('Tip Amount')
plt.ylabel('Frequency')
plt.show()


print("DATA SUMMARY")
print()
print("DATASET SHAPE: ", tips_data.shape)
print()
print(tips_data.head(1))
print()
print("STATISTICAL INFORMATION")
print(tips_data.describe())
print()
print("SUMMARY BY DAY")
print(tips_data.groupby("day").size())
print()
print("DATASET INFORMATION")
print(tips_data.info())
print()

from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

mae = mean_absolute_error(y_test, linear_reg.predict(X_test))
mse = mean_squared_error(y_test, linear_reg.predict(X_test))
rmse = np.sqrt(mean_squared_error(y_test, linear_reg.predict(X_test)))
r_squared = r2_score(y_test, linear_reg.predict(X_test))

print()
print(f"Mean Absolute Error: {mae}")
print(f"Mean Squared Error: {mse}")
print(f"Root Mean Squared Error: {rmse}")
print(f"R-squared: {r_squared}")