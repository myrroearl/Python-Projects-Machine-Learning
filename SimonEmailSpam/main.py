import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.feature_extraction.text import CountVectorizer, TfidfTransformer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier

data = pd.read_csv("SimonEmailSpam\spam_fixed.csv")

X_data = data['v2'] 
y_data = data['v1'].map({'ham': 0, 'spam': 1}) 

X_data_list = X_data.tolist()


count_vectorizer = CountVectorizer()
X_counts = count_vectorizer.fit_transform(X_data_list)

tfidf_transformer = TfidfTransformer()
X_tfidf = tfidf_transformer.fit_transform(X_counts)

X_train, X_test, y_train, y_test = train_test_split(X_tfidf, y_data, test_size=0.2, random_state=42)


classifier_NB = MultinomialNB()
classifier_LR = LogisticRegression(max_iter=1000)
classifier_RF = RandomForestClassifier()
classifier_SVM = SVC()
classifier_KNN = KNeighborsClassifier()

print('DATA MODEL ACCURACY:')
classifiers = {
    'Multinomial Naive Bayes': classifier_NB,
    'Logistic Regression': classifier_LR,
    'Random Forest': classifier_RF,
    'Support Vector Machine': classifier_SVM,
    'K-Nearest Neighbors': classifier_KNN
}

results = {}
for clf_name, clf in classifiers.items():
    clf.fit(X_train, y_train)
    y_pred = clf.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    results[clf_name] = accuracy

    print(f"{clf_name} Accuracy: {accuracy}")
    print()

print("\nSpot Check Results:")
print(results)


conf_matrix = confusion_matrix(y_test, y_pred)

classifiers = list(results.keys())
accuracies = list(results.values())

plt.figure(figsize=(10, 6))
plt.bar(classifiers, accuracies, color='lightgreen') 
plt.xlabel('Classifiers')
plt.ylabel('Accuracy')
plt.title('Accuracy of Different Classifiers')
plt.xticks(rotation=45)
plt.ylim(0, 1)
plt.grid(axis='y')
plt.tight_layout()
plt.show()

sns.heatmap(conf_matrix, annot=True, fmt='d', cmap='YlGnBu') 
plt.ylabel('Actual')
plt.title('Confusion Matrix')
plt.show()


plt.figure(figsize=(10, 6))
plt.barh(classifiers, accuracies, color='salmon') 
plt.xlabel('Accuracy')
plt.title('Classifier Accuracies')
plt.xlim(0, 1)
plt.show()


plt.figure(figsize=(6, 6))
sns.countplot(data['v1'], palette='Set2')
plt.xlabel('Email Type')
plt.ylabel('Count')
plt.title('Count of Spam and Ham Emails')
plt.show()

print("DATASET")
print()
print("DIMENSION : ", data.shape)
print()
print(data.head(2))
print()
print()
print("STATISTICS DATA")
print(data.describe())
print()
print("SUMMARY: ")
print(data.groupby("v1").size()) 
print()