import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import matplotlib.pyplot as plt
from sklearn.preprocessing import LabelEncoder

# Load the dataset
unemployment_data = pd.read_csv('StephUnemployment/Unemployment in India.csv')

print("DATASET")
print()
print("DIMENSION : ", unemployment_data.shape)
print()
print(unemployment_data.head(2))
print()
print()
print("STATISTICS DATA")
print(unemployment_data.describe())
print()
print("SUMMARY: ")
print(unemployment_data.groupby("Region").size())
print()
print("INFO: ")
print(unemployment_data.info())
print()

label_encoder = LabelEncoder()
unemployment_data['FreqEncoded'] = label_encoder.fit_transform(unemployment_data['Frequency'])
unemployment_data['AreaEncoded'] = label_encoder.fit_transform(unemployment_data['Area'])

X = unemployment_data[['Estimated Employed', 'Estimated Labour Participation Rate (%)', 'FreqEncoded', 'AreaEncoded']]
y = unemployment_data['Estimated Unemployment Rate (%)']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print(f'Modified Mean Squared Error: {mse}')
print(f'Modified R-squared: {r2}')
print()

result_df = pd.DataFrame({'Actual_Unemployment_Rate': y_test, 'Predicted_Unemployment_Rate': y_pred})
print(result_df)

plt.scatter(y_test, y_pred, color='blue')
plt.xlabel('Actual Unemployment Rate (%)')
plt.ylabel('Predicted Unemployment Rate (%)')
plt.title('Modified Unemployment Rate Prediction')
plt.show()

plt.scatter(X_test['Estimated Employed'], y_test, color='blue')
plt.scatter(X_test['Estimated Employed'], y_pred, color='red')
plt.xlabel('Modified Estimated Employed')
plt.ylabel('Unemployment Rate')
plt.title('Unemployment Rate vs. Modified Estimated Employed')
plt.show()


plt.scatter(X_test['Estimated Labour Participation Rate (%)'], y_test, color='blue')
plt.scatter(X_test['Estimated Labour Participation Rate (%)'], y_pred, color='red')
plt.xlabel('Modified Estimated Labour Participation Rate (%)')
plt.ylabel('Unemployment Rate')
plt.title('Unemployment Rate vs. Modified Labour Participation Rate')
plt.show()
