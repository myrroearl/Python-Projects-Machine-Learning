import numpy as np # linear algebra
import pandas as pd

df = pd.read_csv('WaitertTipPrediction/tips.csv')

print("DATASET")
print()
print("DIMENSION : ", df.shape)
print()
print(df.head(1))
print()
print()
print("STATISTICS DATA")
print(df.describe())
print()
print("SUMMARY: ")
print(df.groupby("day").size())
print()
print()
print("INFO: ")
print(df.info())
print()


list(df.columns)

li = ['sex', 'smoker', 'day', 'time']
for i in li:
    print(df[i].unique())


from sklearn.preprocessing import LabelEncoder
le = LabelEncoder()
for i in li:
    df[i] = le.fit_transform(df[i])


df.head()

import seaborn as sns

sns.pairplot(df)

X,y = df.drop('tip',axis=1),df['tip']
from sklearn.model_selection import train_test_split
X_train,X_test, y_train, y_test = train_test_split(X,y,test_size=0.2)

from sklearn.linear_model import LinearRegression

lr = LinearRegression()
lr.fit(X_train,y_train)

from sklearn.metrics import mean_absolute_error
mae = mean_absolute_error(y_test, lr.predict(X_test))
mae

from sklearn.metrics import mean_squared_error
mse = mean_squared_error(y_test, lr.predict(X_test))
mse

import numpy as np
rmse = np.sqrt(mean_squared_error(y_test, lr.predict(X_test)))
rmse

from sklearn.metrics import r2_score
r_squared = r2_score(y_test, lr.predict(X_test))
r_squared

print()
print(f"Mean Absolute Error (MAE): {mae}")
print(f"Mean Squared Error (MSE): {mse}")
print(f"Root Mean Squared Error (RMSE): {rmse}")
print(f"R-squared (R²): {r_squared}")

import matplotlib.pyplot as plt
# Visualization of 'tip' distribution
plt.figure(figsize=(8, 6))
sns.histplot(df['tip'], kde=True, bins=30)
plt.title('Distribution of Tips')
plt.xlabel('Tip Amount')
plt.ylabel('Frequency')
plt.show()

# Visualization of correlation matrix
plt.figure(figsize=(10, 8))
corr = df.corr()
sns.heatmap(corr, annot=True, cmap='coolwarm', fmt='.2f')
plt.title('Correlation Matrix')
plt.show()

# Visualization of predicted vs. actual values
plt.figure(figsize=(8, 6))
plt.scatter(y_test, lr.predict(X_test))
plt.plot([0, 10], [0, 10], '--k')  # Diagonal line for reference
plt.title('Actual vs. Predicted Values')
plt.xlabel('Actual Values')
plt.ylabel('Predicted Values')
plt.show()