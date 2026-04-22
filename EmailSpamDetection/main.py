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

with open("EmailSpamDetection/spam.csv", 'rb') as file:
    data = file.read().decode('utf-8', errors='ignore')

with open("EmailSpamDetection/spam_fixed.csv", 'wb') as file:
    file.write(data.encode('utf-8'))

data = pd.read_csv("EmailSpamDetection/spam_fixed.csv")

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
print("INFO: ")
print(data.info())
print()

X = data['v2']
y = data['v1']

y = y.map({'ham': 0, 'spam': 1})
X = X.tolist()

count_vectorizer = CountVectorizer()
X_counts = count_vectorizer.fit_transform(X)

tfidf_transformer = TfidfTransformer()
X_tfidf = tfidf_transformer.fit_transform(X_counts)

X_train, X_test, y_train, y_test = train_test_split(X_tfidf, y, test_size=0.2, random_state=42)

classifier = MultinomialNB()
classifier.fit(X_train, y_train)

y_pred = classifier.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", accuracy)
print()

conf_matrix = confusion_matrix(y_test, y_pred)
print("Confusion Matrix:")
print(conf_matrix)
print()

class_report = classification_report(y_test, y_pred)
print("Classification Report:")
print(class_report)
print()

sample_emails = [
    "Go until jurong point, crazy.. Available only in bugis n great world la e buffet...",
    "Free entry in 2 a wkly comp to win FA Cup final tkts 21st May 2005. Text FA to 87121 to receive entry question(std txt rate)T&C's apply 08452810075over18's",
    "I'm gonna be home soon and i don't want to talk about this stuff anymore tonight, k? I've cried enough today."
]

sample_emails_counts = count_vectorizer.transform(sample_emails)
sample_emails_tfidf = tfidf_transformer.transform(sample_emails_counts)

sample_predictions = classifier.predict(sample_emails_tfidf)
sample_predictions = ['spam' if pred == 1 else 'ham' for pred in sample_predictions]
print("Sample Email Predictions:", sample_predictions)
print()

def spot_check_classifiers(X_train, X_test, y_train, y_test):
    classifiers = {
        'Multinomial Naive Bayes': MultinomialNB(),
        'Logistic Regression': LogisticRegression(max_iter=1000),
        'Random Forest': RandomForestClassifier(),
        'Support Vector Machine': SVC(),
        'K-Nearest Neighbors': KNeighborsClassifier()
    }

    results = {}
    for clf_name, clf in classifiers.items():
        clf.fit(X_train, y_train)
        y_pred = clf.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)
        results[clf_name] = accuracy

        print(f"{clf_name} Accuracy: {accuracy}")
        print()
    return results

spot_check_results = spot_check_classifiers(X_train, X_test, y_train, y_test)
print("\nSpot Check Results:")
print(spot_check_results)


sns.heatmap(conf_matrix, annot=True, fmt='d', cmap='Blues')
plt.xlabel('Predicted')
plt.ylabel('Actual')
plt.title('Confusion Matrix')
plt.show()
    

classifiers = list(spot_check_results.keys())
accuracies = list(spot_check_results.values())

plt.figure(figsize=(10, 6))
plt.barh(classifiers, accuracies, color='skyblue')
plt.xlabel('Accuracy')
plt.title('Classifier Accuracies')
plt.xlim(0, 1) 
plt.show()

plt.figure(figsize=(10, 6))

classifiers = list(spot_check_results.keys())
accuracies = list(spot_check_results.values())

plt.bar(classifiers, accuracies, color='skyblue')
plt.xlabel('Classifiers')
plt.ylabel('Accuracy')
plt.title('Accuracy of Different Classifiers')
plt.xticks(rotation=45)
plt.ylim(0, 1)  
plt.grid(axis='y')  
plt.tight_layout()

plt.show()

plt.figure(figsize=(6, 6))
sns.countplot(data['v1'])
plt.xlabel('Email Type')
plt.ylabel('Count')
plt.title('Count of Spam and Ham Emails')
plt.show()