from pickle import dump
from sklearn.svm import SVC
from sklearn.naive_bayes import BernoulliNB
from sklearn.linear_model import LogisticRegression
import numpy as np

trainingDataArray = []
labelsArray = []

trainingDataFile = open("TrainingData.txt", "r")
for line in trainingDataFile:
    data = line.split(",")

    mach = float(data[0])
    narc = float(data[1])
    psych = float(data[2])
    scores = [mach, narc, psych]
    trainingDataArray.append(scores)
    label = int(data[-1].replace("\n", ""))
    labelsArray.append(label)
    # Here you would typically add the features and label to your training set
    # For example:
    # X.append(features)
    # y.append(label)
trainingDataFile.close()

trainingData = np.array(trainingDataArray)
trainingLabels = np.array(labelsArray)
print(trainingData.shape)
print(trainingLabels)

linearSVC = SVC(kernel="linear", C=1.0, random_state=42)
linearSVC.fit(trainingData, trainingLabels)
print("Linear SVC Classifier trained.")
print(
    linearSVC.predict(
        [
            [80, 80, 80],
            [10, 15, 20],
            [0, 0, 0],
            [100, 100, 100],
            [50, 50, 50],
            [0, 100, 100],
            [100, 0, 0],
            [0, 50, 50],
            [20, 80, 80],
            [80, 20, 80],
            [50, 0, 0],
            [40, 0, 0],
            [30, 0, 0],
            [30, 20, 10],
            [15, 0, 0],
            [10, 50, 50],
            [0, 0, 0],
        ]
    )
)
dump(linearSVC, open("../linearSVCClassifier.pkl", "wb"))

polySVC = SVC(kernel="poly", degree=3, C=1.0, random_state=42)
polySVC.fit(trainingData, trainingLabels)
print("Polynomial SVC Classifier trained.")
print(
    polySVC.predict(
        [
            [80, 80, 80],
            [10, 15, 20],
            [0, 0, 0],
            [100, 100, 100],
            [50, 50, 50],
            [0, 100, 100],
            [100, 0, 0],
            [0, 50, 50],
            [20, 80, 80],
            [80, 20, 80],
            [50, 0, 0],
            [40, 0, 0],
            [30, 0, 0],
            [30, 20, 10],
            [15, 0, 0],
            [40, 50, 50],
            [0, 0, 0],
        ]
    )
)
dump(polySVC, open("../polySVCClassifier.pkl", "wb"))

rbfSVC = SVC(kernel="rbf", C=1.0, gamma="scale", random_state=42)
rbfSVC.fit(trainingData, trainingLabels)
print("RBF SVC Classifier trained.")
print(
    rbfSVC.predict(
        [
            [80, 80, 80],
            [10, 15, 20],
            [0, 0, 0],
            [100, 100, 100],
            [50, 50, 50],
            [0, 100, 100],
            [100, 0, 0],
            [0, 50, 50],
            [20, 80, 80],
            [80, 20, 80],
            [50, 0, 0],
            [40, 0, 0],
            [30, 0, 0],
            [30, 20, 10],
            [15, 0, 0],
            [10, 50, 50],
            [0, 0, 0],
            [40, 40, 40],
        ]
    )
)
dump(rbfSVC, open("../rbfSVCClassifier.pkl", "wb"))

sigmoidSVC = SVC(kernel="sigmoid", C=1.0, gamma="scale", random_state=42)
sigmoidSVC.fit(trainingData, trainingLabels)
print("Sigmoid SVC Classifier trained.")
print(
    sigmoidSVC.predict(
        [
            [80, 80, 80],
            [10, 15, 20],
            [0, 0, 0],
            [100, 100, 100],
            [50, 50, 50],
            [0, 100, 100],
            [100, 0, 0],
            [0, 50, 50],
            [40, 80, 80],
            [80, 20, 80],
            [50, 0, 0],
            [40, 0, 0],
            [30, 0, 0],
            [30, 20, 10],
            [15, 0, 0],
            [10, 50, 50],
            [0, 0, 0],
        ]
    )
)
dump(sigmoidSVC, open("../sigmoidSVCClassifier.pkl", "wb"))

logisticCLF = LogisticRegression(random_state=42, max_iter=1000)
logisticCLF.fit(trainingData, trainingLabels)
print("Logistic Regression Classifier trained.")
print(
    logisticCLF.predict(
        [
            [80, 80, 80],
            [10, 15, 20],
            [0, 0, 0],
            [100, 100, 100],
            [50, 50, 50],
            [0, 100, 100],
            [100, 0, 0],
            [0, 50, 50],
            [20, 80, 80],
            [80, 20, 80],
            [50, 0, 0],
            [40, 0, 0],
            [30, 0, 0],
            [30, 20, 10],
            [15, 0, 0],
            [10, 50, 50],
            [0, 0, 0],
        ]
    )
)
dump(logisticCLF, open("../logisticClassifier.pkl", "wb"))

naiveBayesCLF = BernoulliNB()
naiveBayesCLF.fit(trainingData, trainingLabels)
print("Naive Bayes Classifier trained.")
print(
    naiveBayesCLF.predict(
        [
            [80, 80, 80],
            [10, 15, 20],
            [0, 0, 0],
            [100, 100, 100],
            [50, 50, 50],
            [0, 100, 100],
            [100, 0, 0],
            [0, 50, 50],
            [20, 80, 80],
            [80, 20, 80],
            [50, 0, 0],
            [40, 0, 0],
            [30, 0, 0],
            [30, 20, 10],
            [15, 0, 0],
            [10, 50, 50],
            [0, 0, 0],
        ]
    )
)
dump(naiveBayesCLF, open("../naiveBayesClassifier.pkl", "wb"))

# Polynomial seems best for this data set
