import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn import datasets
from sklearn.model_selection import train_test_split, cross_val_score, StratifiedKFold
from sklearn.linear_model import LogisticRegression
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.tree import DecisionTreeClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# Load Iris dataset
iris_data = pd.read_csv("FinalCaseStudy\Iris.csv")


# Mapping for label to species
label_to_species = {0: 'setosa', 1: 'versicolor', 2: 'virginica'}

# Separating features and target
X = iris_data.drop(columns=["Species"])
y = iris_data["Species"]

# Load Iris dataset from sklearn
iris = datasets.load_iris()
X = iris.data 
y = iris.target  
target_names = ['setosa','versicolor','virginica']

# Split data into train and test sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# List of models to evaluate
models = []
models.append(('LR', LogisticRegression(solver='liblinear', multi_class='ovr')))
models.append(('LDA', LinearDiscriminantAnalysis()))
models.append(('KNN', KNeighborsClassifier()))
models.append(('CART', DecisionTreeClassifier()))
models.append(('NB', GaussianNB()))
models.append(('SVM', SVC(gamma='auto')))

# Evaluate each model in turn
results = []
names = []

# K-Nearest Neighbors Classifier
knn = KNeighborsClassifier(n_neighbors=3)
knn.fit(X_train, y_train)
y_pred = knn.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
confusion = confusion_matrix(y_test, y_pred)
classification_rep = classification_report(y_test, y_pred, target_names=target_names)

# Print evaluation metrics for KNN
print("\nK-Nearest Neighbors Classifier Results:")
print(f"Accuracy of KNN classifier: {accuracy * 100:.2f}%")
print("Confusion Matrix:")
for row, species in zip(confusion, target_names):
    print(f"{species}: {row}")
print("\nClassification Report:")
print(classification_rep)

# Visualization
iris_data.plot(kind="box", subplots=True, sharex=False, sharey=False, color='blue')  # Change box plot color
plt.show()
pd.plotting.scatter_matrix(iris_data, color='green')  # Change scatter matrix color
plt.show()

plt.figure(figsize=(8, 6))
plt.imshow(confusion, interpolation='nearest', cmap=plt.cm.Greens)  # Change confusion matrix color map to Greens
plt.title('Confusion Matrix')
plt.colorbar()
tick_marks = np.arange(len(target_names))
plt.xticks(tick_marks, target_names, rotation=45)
plt.yticks(tick_marks, target_names)
plt.ylabel('True Label')
plt.xlabel('Predicted Label')
for i in range(len(target_names)):
    for j in range(len(target_names)):
        plt.text(j, i, f'{confusion[i, j]}', ha='center', va='center', color='white')
plt.show()



# Summarize the dataset
print("DATASET")
print("DIMENSION : ", iris_data.shape)
print(iris_data.head(0))
print("STATISTICS DATA")
print(iris_data.describe())
print("SUMMARY: ")
print(iris_data.groupby("Species").size())

print("ALGORITHM: ")
for name, model in models:
    kfold = StratifiedKFold(n_splits=10, random_state=1, shuffle=True)
    cv_results = cross_val_score(model, X_train, y_train, cv=kfold, scoring='accuracy')
    results.append(cv_results)
    names.append(name)
    print(f"{name}: Mean Accuracy: {cv_results.mean():.4f} (Std: {cv_results.std():.4f})")
