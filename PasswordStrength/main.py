import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

data = pd.read_csv("PasswordStrength\data.csv")

print("DATASET")
print("DIMENSION : ", data.shape)
print(data.head())
print()
print("STATISTICS DATA")
print(data.describe())
print()
print("SUMMARY: ")
print(data.groupby("password").size())
print()
print("INFO: ")
print(data.info())
print()

data = data.dropna()
data["strength"] = data["strength"].map({0: "Weak", 
                                         1: "Medium",
                                         2: "Strong"})
print(data.sample(5))

def word(password):
    character=[]
    for i in password:
        character.append(i)
    return character
  
x = np.array(data["password"])
y = np.array(data["strength"])

tdif = TfidfVectorizer()
x = tdif.fit_transform(x)
xtrain, xtest, ytrain, ytest = train_test_split(x, y, 
                                                test_size=0.05, 
                                                random_state=42)

model = RandomForestClassifier()
model.fit(xtrain, ytrain)
print(model.score(xtest, ytest))
print()

import getpass
user = getpass.getpass("Enter Password: ")
data = tdif.transform([user]).toarray()
output = model.predict(data)
print('Entered Password is: ' + user)
print(output)
print()

import matplotlib.pyplot as plt

importances = model.feature_importances_

vectorizer = tdif

words = vectorizer.get_feature_names_out()


feature_importance = pd.DataFrame({'Word': words, 'Importance': importances})
feature_importance = feature_importance.sort_values(by='Importance', ascending=False)


top_n = 20 
plt.figure(figsize=(10, 8))
plt.barh(feature_importance['Word'][:top_n], feature_importance['Importance'][:top_n])
plt.xlabel('Importance')
plt.title('Top {} Character Importance for Password Strength Prediction'.format(top_n))
plt.gca().invert_yaxis()  

from sklearn.metrics import confusion_matrix
import seaborn as sns

# Predict on the test set
predictions = model.predict(xtest)

# Create a confusion matrix
conf_matrix = confusion_matrix(ytest, predictions)

# Plotting the confusion matrix
plt.figure(figsize=(8, 6))
sns.heatmap(conf_matrix, annot=True, fmt='d', cmap='Blues')
plt.xlabel('Predicted')
plt.ylabel('Actual')
plt.title('Confusion Matrix')
plt.show()

from sklearn.metrics import roc_curve, auc

binary_ytest = (ytest != 'Strong').astype(int)
binary_predictions = (predictions != 'Strong').astype(int)

# Compute ROC curve and AUC
fpr, tpr, _ = roc_curve(binary_ytest, binary_predictions)
roc_auc = auc(fpr, tpr)

# Plot ROC curve
plt.figure()
plt.plot(fpr, tpr, color='darkorange', lw=2, label='ROC curve (area = %0.2f)' % roc_auc)
plt.plot([0, 1], [0, 1], color='navy', lw=2, linestyle='--')
plt.xlabel('False Positive Rate')
plt.ylabel('True Positive Rate')
plt.title('Receiver Operating Characteristic (ROC) Curve')
plt.legend(loc="lower right")
plt.show()

print()

# Display more details about the feature importance
print("Feature Importance:")
print(feature_importance.head(10))  # Print the top 10 important features
print()

# Display the confusion matrix
print("Confusion Matrix:")
print(conf_matrix)
print()

# Display ROC curve details
print("ROC Curve and AUC:")
print("AUC:", roc_auc)
