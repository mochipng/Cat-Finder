# easy cat finder app

import sys, apiClient, requests

# windows, containers, custom widgets
from PyQt5.QtWidgets import QLabel, QMainWindow, QSpacerItem, QSizePolicy, QLineEdit, QApplication, QPushButton, QVBoxLayout, QWidget
# font, color, images, drawing
from PyQt5.QtGui import QFont, QPixmap
# objects, timing, signals, events
from PyQt5.QtCore import Qt
from io import BytesIO

breedMap = apiClient.getBreeds()

# create main window
class MainWindow(QMainWindow):
    # get setup from QMainWindow
    def __init__(self):
        super().__init__()

        # window title and size
        self.setWindowTitle("Cat Finder")
        self.resize(600,400)
        self.setMaximumHeight(400)

        # widgets
        self.label = QLabel("Cat Finder")
        self.label.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        self.label.setStyleSheet(""" 
            color:red;
            padding:10px;
            font-family: Arial;
            font-size: 40px;
            font-weight: bold;     
        """)

        self.info = QLabel("Cat image lookup by breed using The Cat API")
        self.info.setAlignment(Qt.AlignmentFlag.AlignHCenter)

        self.image = QLabel("Your cat will appear here.")
        self.image.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.image.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Minimum)

        self.inputText = QLineEdit()
        self.inputText.setPlaceholderText("Enter a cat breed!")
        self.inputText.setStyleSheet("""
        padding:10px;
        border-radius:10px;
        background-color:lightgrey;
        font-family: Arial;
        font-size: 12px;
        """)

        self.button = QPushButton("Search")
        self.button.setFont(QFont("Arial", 15))
        self.button.setStyleSheet("""
            padding:20px;
            border-radius:15px;
            background-color:red;
            font-family: Arial;
            font-size: 15px;
            color: white;
        """)
        self.button.clicked.connect(self.findCat)
        

        # layout
        layout = QVBoxLayout()
        layout.setContentsMargins(20,20,20,20)

        layout.addWidget(self.label)
        layout.addWidget(self.info)
        layout.addSpacing(10)
        layout.addWidget(self.inputText, alignment=Qt.AlignmentFlag.AlignVCenter)
        layout.addSpacing(10)
        layout.addWidget(self.image)
        layout.addSpacing(10)
        layout.addWidget(self.button)

        # container to set layout
        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

    def findCat(self):
        userText = self.inputText.text().strip().lower()
        breedId = breedMap.get(userText)

        if breedId:
            cat = apiClient.getCat(breedId)

            if cat:
                imageUrl = cat['url']

                # download the image and load
                response = requests.get(imageUrl)
                response.raise_for_status()
                imageData = response.content

                pixmap = QPixmap()
                pixmap.loadFromData(imageData)

                pixmap = pixmap.scaled(500,500, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
                self.image.setPixmap(pixmap)

            else:
                self.image.setPixmap(QPixmap()) 
                self.image.setText("No images found for your breed.")
                self.image.adjustSize()
        else:
            self.image.setPixmap(QPixmap()) 
            self.image.setText("Breed not found.")
            self.image.adjustSize()


# prepare app enviroment / starting process
app = QApplication(sys.argv)

# define window to show
window = MainWindow()
window.show()

# run app + make sure closes cleanly
sys.exit(app.exec_())