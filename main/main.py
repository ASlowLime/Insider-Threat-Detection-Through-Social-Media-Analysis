from atproto_client.exceptions import BadRequestError, NetworkError
import mistralai as m
from utils import startBlueSkyClient, startMistralClient, getScores, blueSkyRead
from pickle import load

from atproto import Client
from PyQt5.QtWidgets import (
    QVBoxLayout,
    QWidget,
    QHBoxLayout,
    QPushButton,
    QSizePolicy,
    QFrame,
    QLabel,
    QComboBox,
    QCheckBox,
    QLineEdit,
    QApplication,
)
from PyQt5.QtCore import Qt, QSize, QDate
from PyQt5.QtGui import QPalette, QColor, QIcon
import sys
import threading as t


def is_number(s):
    try:
        float(s)
        return True
    except ValueError:
        return False


class borderedQFrame(QFrame):
    def __init__(self):
        super().__init__()


windowWidth = 1280
windowHeight = 720


class ContentWidget(QWidget):

    def __init__(self, parent=None):
        super().__init__(parent)
        self.resize(windowWidth, windowHeight)

        screen_geometry = QApplication.desktop().screenGeometry()
        screen_height = screen_geometry.height()
        mainLayout = QVBoxLayout()
        mainLayout.setContentsMargins(0, 0, 0, 0)  # Remove padding from the layout
        mainLayout.setSpacing(0)  # No spacing between elements
        self.setLayout(mainLayout)  # Apply the main layout to the widget
        self.setStyleSheet(
            """
                            
                            QFrame{
                                background-color: #F0F0F0;
                                font-size: 18px;}
                            QLabel{
                                font-size: 18px;
                            }
                            QLineEdit
                            {
                                font-size: 24px;
                            }
                            borderedQFrame{
                                background-color: #F0F0F0;
                                border : 1px solid #CECECE;
                                border-top-left-radius : 20px;
                                border-top-right-radius : 20px;
                                border-bottom-left-radius : 20px;
                                border-bottom-right-radius : 20px;}"""
        )
        contentAreaFrame = QFrame()
        contentAreaFrame.setFrameStyle(QFrame.NoFrame)  # No border around the frame
        contentAreaFrame.setBaseSize(600, 100)
        contentAreaFrame.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        # Layout for the contentArea frame
        contentAreaLayout = QVBoxLayout()
        contentAreaLayout.setContentsMargins(
            25, 25, 25, 25
        )  # 25 pixels padding on all sides
        contentAreaLayout.setSpacing(10)  
        contentAreaFrame.setLayout(contentAreaLayout)  # Apply the layout to the frame

        mainLayout.addWidget(contentAreaFrame)

        inputFrame = borderedQFrame()
        inputFrame.setBaseSize(1500, 200)
        # inputFrame.setSizePolicy(QSizePolicy.Expanding,QSizePolicy.Expanding)

        inputLayout = QVBoxLayout()
        inputLayout.setAlignment(Qt.AlignTop)
        inputLayout.setContentsMargins(25, 25, 25, 25)  # Pad 25 pixels each way
        inputLayout.setSpacing(10)  

        inputFrame.setLayout(inputLayout)

        contentAreaLayout.addWidget(inputFrame)

        settingsFrame = borderedQFrame()
        settingsFrame.setBaseSize(1500, 200)
        settingsFrame.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        settingsLayout = QVBoxLayout()
        settingsLayout.setContentsMargins(25, 25, 25, 25)  # Pad 25 pixels each way

        #settingsLayout.setSpacing(10)  
        settingsFrame.setLayout(settingsLayout)

        contentAreaLayout.addWidget(settingsFrame)

        dropDownFrame = QFrame()
        dropDownFrame.setBaseSize(600, 60)
        dropDownFrame.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Minimum)
        dropDownLayout = QHBoxLayout()

        dropDownFrame.setLayout(dropDownLayout)
        settingsLayout.addWidget(dropDownFrame)

        repetitionsFrame = QFrame()
        repetitionsFrame.setBaseSize(600, 60)
        repetitionsFrame.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Minimum)
        repetitionsLayout = QHBoxLayout()
        
        repetitionsFrame.setLayout(repetitionsLayout)
        settingsLayout.addWidget(repetitionsFrame)

        outputFrame = borderedQFrame()
        outputFrame.setBaseSize(1500, 200)

        outputFrame.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        outputLayout = QVBoxLayout()
        # outputLayout.setAlignment(Qt.AlignCenter)
        outputLayout.setContentsMargins(25, 25, 25, 25)  # Pad 25 pixels each way
        outputLayout.setSpacing(0)  # No spacing between elements

        outputFrame.setLayout(outputLayout)

        contentAreaLayout.addWidget(outputFrame)

        buttonFrame = QFrame()
        buttonFrame.setBaseSize(600, 60)
        buttonFrame.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)

        buttonLayout = QHBoxLayout()
        buttonLayout.setContentsMargins(25, 25, 25, 25)
        buttonLayout.setSpacing(10)

        buttonFrame.setLayout(buttonLayout)

        mainLayout.addWidget(buttonFrame)

        inputLabel = QLabel("Enter Bluesky handle of user to be analysed:")
        inputLabel.setAlignment(Qt.AlignVCenter)
        self.inputField = QLineEdit("")
        self.inputField.setAlignment(Qt.AlignVCenter)
        inputLayout.addWidget(inputLabel)
        inputLayout.addWidget(self.inputField)

        self.includeLikesCheckbox = QCheckBox("Include likes?")
        self.includeLikesCheckbox.setChecked(False)
        self.includeLikesCheckbox.setStyleSheet("font-size: 18px;")
        settingsLayout.addWidget(self.includeLikesCheckbox)

        modelLabel = QLabel("Select model to use:")   
        dropDownLayout.addWidget(modelLabel)

        self.modelDropDown = QComboBox()
        self.modelDropDown.addItem("Linear SVC")
        self.modelDropDown.addItem("Polynomial SVC")
        self.modelDropDown.addItem("RBF SVC")
        self.modelDropDown.addItem("Sigmoid SVC")
        self.modelDropDown.addItem("Logistic Regression")
        self.modelDropDown.addItem("Naive Bayes")
        self.modelDropDown.setCurrentIndex(0)
        
        self.modelDropDown.setStyleSheet("font-size: 18px;")
        self.modelDropDown.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)

        dropDownLayout.addWidget(self.modelDropDown)

        repetitionsLabel = QLabel("Number of repetitions:")
        self.repetitionsField = QLineEdit("15")
        self.repetitionsField.setStyleSheet("font-size: 18px;")

        repetitionsLayout.addWidget(repetitionsLabel)
        repetitionsLayout.addWidget(self.repetitionsField)

        self.outputLabel = QLabel("Press \"Analyse\" to get results.")
        self.outputLabel.setAlignment(Qt.AlignLeft)
        self.outputLabel.setWordWrap(True)
        outputLayout.addWidget(self.outputLabel)
        self.outputLabel.setBaseSize(1500, 200)

        self.analyseButton = QPushButton("Analyse")
        self.analyseButton.clicked.connect(self.analysisButtonClicked)
        self.analyseButton.setStyleSheet(
            "background-color: #1FC7F5; color: white; font-weight: bold"
        )

        buttonLayout.addWidget(self.analyseButton)

    def analysisButtonClicked(self):
        """Multithreading to allow the GUI to remain responsive while the analysis is being done"""
        proc = t.Thread(target=self.doAnalysis, args=(int(self.repetitionsField.text()), [0, 0, 0]))
        proc.daemon = True
        proc.start()

    def doAnalysis(self,numOfReps=20,scores =[0,0,0]):
        """Does the dark triad analysis and updates the output label"""
        self.analyseButton.setText("Analysing...")

        handle = self.inputField.text()
        try:
            clientPosts, displayName = blueSkyRead(blueskyClient, handle, self.includeLikesCheckbox.isChecked())
        except BadRequestError:
            self.outputLabel.setText(
                "Bad request, please check the handle and try again."
            )
            self.analyseButton.setText("Analyse")
            return
        # Calculate scores x times and calculate the average
        if numOfReps < 1:
            numOfReps = 1
        for i in range(numOfReps):
            calcScores = getScores(mistralClient, mistralModel, clientPosts)
            for j in range(3):
                try:
                    scores[j] += calcScores[j]
                except IndexError: #If the API returns scores in an incorrect format, try again
                    print("Format error, trying again")
                    return self.doAnalysis((numOfReps-i)+1,scores)
                    

        for i in range(3):
            scores[i] = scores[i] / numOfReps
        output = f"{displayName} Report:\n\nEND RESULTS~Machiavellianism: {scores[0]}%, Narcissism: {scores[1]}%, Psychopathy: {scores[2]}%"
        if self.classifyThreat(scores):
            output += (
                "\n\nFLAGGED AS THREAT, RECOMMEND FURTHER PROFESSIONAL ANALYSIS.\n\n"
            )

        else:
            output += "\n\nNOT FLAGGED AS THREAT.\n\n"
        self.outputLabel.setText(output)
        self.analyseButton.setText("Analyse")


    def classifyThreat(self,scores):
        """Uses pre-trained model to determine if the user is a threat or not"""
        #Array of classifiers to be used
        classifiers = [ "../linearSVCClassifier.pkl","../PolySVCClassifier.pkl", "../rbfSVCClassifier.pkl", "../sigmoidSVCClassifier.pkl", "../logisticClassifier.pkl", "../naiveBayesClassifier.pkl"]
        clfIndex = self.modelDropDown.currentIndex()
        classifier = load(open(classifiers[clfIndex], "rb"))
        if classifier.predict([scores]) == [1]:
            return True
        else:
            return False


if __name__ == "__main__":

    try:
        blueskyClient = startBlueSkyClient()
    except NetworkError:
        print("Network error, please check your connection and try again.")
        sys.exit(1)
    mistralClient, mistralModel = startMistralClient()
    app = QApplication(sys.argv)
    win = ContentWidget()
    win.show()
    sys.exit(app.exec_())

