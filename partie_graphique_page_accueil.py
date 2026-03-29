import sys
from PyQt5.QtWidgets import QApplication, QLabel, QMainWindow, QComboBox, QPushButton, QAction
from PyQt5.QtGui import QPixmap, QIcon
from PyQt5.QtCore import QCoreApplication

class Fenetre(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle('Une fenêtre')
        self.setGeometry(300, 100, 1000, 900)

        # Titre principal
        self.unLabel = QLabel(self)
        self.unLabel.setText('QUIZZ!!! spéciale HISTOIRE/GEO / CUTURE Générale ')
        self.unLabel.setStyleSheet('color: black; background-color: white; font-size: 50px; font-style: italic; font-family: Helvetica; font-weight: bold')
        self.unLabel.resize(1000, 100)  # Taille 
        self.unLabel.move(0, 50)  # Position

        self.sousTitre = QLabel(self)
        self.sousTitre.setText('Testez vos connaissances sur différents thèmes !')
        self.sousTitre.setStyleSheet('color: black; font-size: 24px; font-family: Helvetica')
        self.sousTitre.resize(1000, 50)  # Taille 
        self.sousTitre.move(0, 150)  # Position

      
        self.image_label = QLabel(self)
        self.image_label.setPixmap(QPixmap('image_accueil.png'))  
        self.image_label.setScaledContents(True)  # Adapter l'image à la taille du QLabel
        self.image_label.resize(600, 400)  
        self.image_label.move(600, 25) 
        
        self.image2_label = QLabel(self)
        self.image2_label.setPixmap(QPixmap('histoire1.png'))  
        self.image2_label.setScaledContents(True) 
        self.image2_label.resize(300, 200 )
        self.image2_label.move(50, 550)  
        
        self.image3_label = QLabel(self)
        self.image3_label.setPixmap(QPixmap('histoire2.png'))  
        self.image3_label.setScaledContents(True)  
        self.image3_label.resize(300, 200 )
        self.image3_label.move(50, 750) 
        
        self.image4_label = QLabel(self)
        self.image4_label.setPixmap(QPixmap('cultureg.png'))  
        self.image4_label.setScaledContents(True)  # Adapter l'image à la taille du QLabel
        self.image4_label.resize(300, 200)  
        self.image4_label.move(950, 650)  
        
        

        # Définir le fond de la fenêtre principale en gris clair
        # self.setStyleSheet('background-color: lightgrey;')

        self.sousTitre2 = QLabel(self)
        self.sousTitre2.setText('Choissiez le thème et le niveau de difficulté des questions !  ;- )')
        self.sousTitre2.setStyleSheet('color: black; font-size: 24px; font-family: Helvetica')
        self.sousTitre2.resize(1000, 50) 
        self.sousTitre2.move(600, 525)  # 

        self.setStyleSheet('background-color: lightgrey;')

        self.setCentralWidget(self.unLabel)

        self.combo = QComboBox(self)
        self.combo.addItem('Histoire')
        self.combo.addItem('Géographie')
        self.combo.addItem('Culture Générale')
        
        
        self.combo.resize(250, 35)  # Taille du QComboBox
        self.combo.move(550, 600)  # Position du QComboBox 

        # self.combo.activated[str].connect(self.onActivated)

        # def onActivated(self, text):
        #     print(text)

        self.combo2 = QComboBox(self)
        self.combo2.addItem('Facile')
        self.combo2.addItem('Moyen')
        self.combo2.addItem('Difficile')
        
        self.combo2.resize(250, 35)  # Taille du QComboBox
        self.combo2.move(550, 700)  # Position du QComboBox 

       
        # commencer_button = QPushButton("Commencer le Quiz")
        self.button_commencer = QPushButton('Commencer le Quizz  ', self)
        self.button_commencer.setFixedWidth(500)
        self.button_commencer.move(400, 800)

        # Bouton avec une action et une icône
        # Ajout d'une icône "image_accueil.png" au bouton d'action
        #self.button_action = QAction(QIcon("image_accueil.png"), "Bouton image accueil", self)
       # self.button_action.triggered.connect(self.action_clicked)
        #self.button_commencer.setIcon(QIcon("image_accueil.png"))  # Icône du bouton "Commencer le Quizz"

    # Méthode pour gérer les clics d'action
   # def action_clicked(self):
        #print("Action du bouton déclenchée!")


app = QCoreApplication.instance()
if app is None:
    app = QApplication(sys.argv)

window = Fenetre()
window.show()

app.exec_()
