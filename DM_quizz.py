import sys
import json
import random
from PyQt5.QtWidgets import QApplication, QLabel, QMainWindow, QComboBox, QPushButton, QAction, QVBoxLayout, QHBoxLayout, QWidget, QRadioButton, QButtonGroup, QMessageBox, QProgressBar
from PyQt5.QtGui import QPixmap, QIcon
from PyQt5.QtCore import QCoreApplication, Qt, QTimer, QDateTime

class Fenetre(QMainWindow):
    def __init__(self):
        super().__init__()
        
        self.setWindowTitle('Quizz')
        self.setGeometry(0, 0,1850 , 950 )
        self.setStyleSheet('background-color: lightgrey;')# pour le style

        self.questions = []
        self.question_actuelle = 0
        self.score = 0
        self.reponses = []#  variables pour le filtrage de question

        self.configurer_accueil()
        self.configurer_quizz()
        self.afficher_accueil()# Configuration de l'interface d'accueil, quizz, initialisation interface acceuil

    def configurer_accueil(self):
       
        self.unLabel = QLabel(self)
        self.unLabel.setText('QUIZZ!!! spéciale HISTOIRE/GEO / CULTURE Générale')
        self.unLabel.setStyleSheet('color: black; background-color: white; font-size: 50px; font-style: italic; font-family: Helvetica; font-weight: bold')
        self.unLabel.resize(1000, 50)#Taille 
        self.unLabel.move(100, 50)#Position
        self.unLabel.setAlignment(Qt.AlignCenter)#Pour bien aligner au surlignage 

        
        self.sousTitre = QLabel(self)
        self.sousTitre.setText('Testez vos connaissances sur différents thèmes !')

        self.sousTitre.setStyleSheet('color: black; font-size: 25px; font-family: Helvetica')
        self.sousTitre.resize(1000, 50)
        self.sousTitre.move(500,250)
        self.sousTitre.setAlignment(Qt.AlignCenter)

        self.sousTitre3 = QLabel(self)
        self.sousTitre3.setText('10 questions par série/ 360 questions au total/ 120 par thème!')
        self.sousTitre3.setStyleSheet('color: black; font-size: 24px; font-family: Helvetica')
        self.sousTitre3.resize(1000,  50)
        self.sousTitre3.move(500,  450)
        self.sousTitre3.setAlignment(Qt.AlignCenter) # sous titre présentation quizz

        
        self.image_label = QLabel(self)
        self.image_label.setPixmap(QPixmap('image_accueil.png'))
        self.image_label.setScaledContents(True)#Adaptation image qlabel
        self.image_label.resize(550, 400)
        self.image_label.move(1350, 125)#image illustration accueil

        
        self.image2_label = QLabel(self)
        self.image2_label.setPixmap(QPixmap('histoire1.png'))
        self.image2_label.setScaledContents(True)
        self.image2_label.resize(500, 400 )
        self.image2_label.move(30, 150)
        
        self.image3_label = QLabel(self)
        self.image3_label.setPixmap(QPixmap('histoire2.png'))
        self.image3_label.setScaledContents(True)
        self.image3_label.resize(500, 400 )
        self.image3_label.move(30, 550 )
        
        self.image4_label = QLabel(self)
        self.image4_label.setPixmap(QPixmap('cultureg.png'))
        self.image4_label.setScaledContents(True)
        self.image4_label.resize(500, 300 )
        self.image4_label.move(1400, 650)
          # Définir le fond de la fenêtre principale en gris clair
        # self.setStyleSheet('background-color: lightgrey;')

        self.sousTitre2 = QLabel(self)
        self.sousTitre2.setText('Choisissez le thème et le niveau de difficulté des questions ! ;-)')
        self.sousTitre2.setStyleSheet('color: black; font-size: 24px; font-family: Helvetica')
        self.sousTitre2.resize(1000, 50)
        self.sousTitre2.move(525, 525)
        self.sousTitre2.setAlignment(Qt.AlignCenter)


        self.combo = QComboBox(self)
        self.combo.addItem('Histoire')
        self.combo.addItem('Géographie')
        self.combo.addItem('Culture Générale')# selection des thèmes 
        
        self.combo.resize(250, 35)
        self.combo.move(900, 600)
        #self.combo.setStyleSheet('background-color: white; font-size: 16px')

        self.combo2 = QComboBox(self)
        self.combo2.addItem('Facile')
        self.combo2.addItem('Moyen')
        self.combo2.addItem('Difficile')# selection de la difficultés 
        
        self.combo2.resize(250, 35)
        self.combo2.move(900, 700)
        self.combo2.setStyleSheet('background-color: white; font-size: 16px')

        # Bouton commencer
        self.button_commencer = QPushButton('Commencer Le Quizz', self)
        self.button_commencer.setFixedWidth(500)
        self.button_commencer.move(775, 800)
        #self.button_commencer.setStyleSheet('background-color: #4CAF50; color: white; font-size: 20px; padding: 10px; border-radius: 5px')
        self.button_commencer.setStyleSheet('background-color: darkblue; color: white; font-size: 15px')
        
        self.button_commencer.setIcon(QIcon("drapeau-darrivee.png"))  # Icône du bouton "Commencer le Quizz"
        
        self.button_commencer.clicked.connect(self.demarrer_quizz)
# Bouton avec une action et une icône
        # Ajout d'une icône "image_accueil.png" au bouton d'action
        #self.button_action = QAction(QIcon("image_accueil.png"), "Bouton image accueil", self)
       # self.button_action.triggered.connect(self.action_clicked)
        #self.button_commencer.setIcon(QIcon("image_accueil.png"))  # Icône du bouton "Commencer le Quizz"

    # Méthode pour gérer les clics d'action
   # def action_clicked(self):
        #print("Action du bouton déclenchée!")


    def configurer_quizz(self):
        
        self.widget_quizz = QWidget(self)
        self.layout_quizz = QVBoxLayout(self.widget_quizz )
        self.widget_quizz.setGeometry(50, 50, 1400, 1000)# Widget central pour le quiz
        self.widget_quizz.hide()

        # Les Questions
        self.label_question = QLabel()
        self.label_question.setStyleSheet(' background-color: white;font-size: 25px')
        self.layout_quizz.addWidget(self.label_question)

        # Layout pour la barre de progression et le timer
        self.layout_timer = QHBoxLayout()
        
        self.progress_bar = QProgressBar() # Barre de progression
        self.progress_bar.setStyleSheet("QProgressBar { height: 25px;} QProgressBar::chunk {background-color: red;}")
        
        self.progress_bar.setMinimum(0)
        self.layout_timer.addWidget(self.progress_bar)
        
        self.label_timer = QLabel()
        self.label_timer.setStyleSheet('font-size: 20px; color : red ')
        self.layout_timer.addWidget(self.label_timer)# Label pour le compteur de seconde 
        
        self.layout_quizz.addLayout(self.layout_timer) # Ajout le layout du timer

        self.groupe_reponses = QButtonGroup(self) # Groupe de boutons 
        self.boutons_reponses = []
        
        for i in range(4):# pour 4 choix 
            selection = QRadioButton()
            selection.setStyleSheet('font-size: 30px')
            self.boutons_reponses.append(selection)
            self.groupe_reponses.addButton(selection, i)
            self.layout_quizz.addWidget(selection)# selectiondes question

        self.bouton_valider = QPushButton("valider votre choix")
        self.bouton_valider.setStyleSheet('background-color: green; color: white; font-size: 25px')
        self.bouton_valider.clicked.connect(self.verifier_reponse)
        self.layout_quizz.addWidget(self.bouton_valider)

        self.label_score = QLabel("Score: 0/0")
        self.label_score.setStyleSheet('font-size: 30px; color: darkblue')
        self.label_score.setAlignment(Qt.AlignCenter)
        self.layout_quizz.addWidget(self.label_score)

        # Timer en seconde 
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_timer)

    def demarrer_timer(self):
        temps_question = self.questions[self.question_actuelle].get('temps_de_réponse', 20)
        self.temps_restant = temps_question
        
       
        self.progress_bar.setMaximum(temps_question * 1000)# edit du temps 
        self.progress_bar.setValue(temps_question * 1000)
        
        # Démarrer le timer
        self.timer.start(100)  # Met à jour toutes les 100ms plus ça auait fait buger 
        self.temps_debut = QDateTime.currentDateTime()

    def update_timer(self):
        temps_ecoule = self.temps_debut.msecsTo(QDateTime.currentDateTime())
        temps_question = self.questions[self.question_actuelle].get('temps_de_réponse', 20) * 1000
        temps_restant = max(0, temps_question - temps_ecoule)
        
        self.progress_bar.setValue(temps_restant)#barre de progression qui change 
        
        self.label_timer.setText(f"{temps_restant / 1000:.1f}s")
        
        # Si le temps est écoulé
        if temps_restant <= 0:
            self.timer.stop()
            QMessageBox.information(self, "Temps écoulé!", "Le temps est écoulé!")
            self.question_actuelle += 1
            self.afficher_question()

    def arreter_timer(self):
        self.timer.stop()

    def afficher_accueil(self):
        self.widget_quizz.hide()
        self.unLabel.show()
        self.sousTitre.show()
        self.sousTitre2.show()
        self.combo.show()
        self.combo2.show()
        self.button_commencer.show()
        # Afficher les images
        self.image_label.show()
        self.image2_label.show()
        self.image3_label.show()
        self.image4_label.show()

    def charger_donnees(self):
        try:
            with open('questions.json', 'r', encoding='utf-8') as file:# utf pour prendre tout les caractere 
                dico_questions = json.load(file)
                
            theme_map = {
                'Histoire': 'histoire',
                'Géographie': 'geographie',
                'Culture Générale': 'culture'
            }
            
            theme = theme_map[self.combo.currentText()]
            difficulte = self.combo2.currentText().lower()

            questions_filtrees = []
            for i in dico_questions:
                if 'theme' in i and 'difficulte' in i:
                    if i['theme'] == theme and i['difficulte'] == difficulte:
                        questions_filtrees.append(i)

            self.questions = []
            liste_questions = []
            nombre_questions = min(10, len(questions_filtrees))

            while len(self.questions) < nombre_questions:
                q_aléatoire = random.randint(0, len(questions_filtrees ) - 1)
                if q_aléatoire not in liste_questions:
                    liste_questions.append(q_aléatoire)
                    self.questions.append(questions_filtrees[q_aléatoire])

        except FileNotFoundError:
            QMessageBox.critical(self, "Erreur", 
                "Le fichier questions.json n'a pas été trouvé.")
            self.questions = []

    def demarrer_quizz(self):
        self.charger_donnees()
        if not self.questions:
            return

       
        self.unLabel.hide()
        self.sousTitre.hide()
        self.sousTitre2.hide()
        self.combo.hide()
        self.combo2.hide()
        self.button_commencer.hide()
        self.image_label.hide()
        self.image2_label.hide()
        self.image3_label.hide()
        self.image4_label.hide()# Cacher Page acceuil

       
        self.widget_quizz.show()
        self.question_actuelle = 0
        self.score = 0
        self.afficher_question()#affiche Page quizz

    def afficher_question(self):
        if self.question_actuelle < len(self.questions):
            question = self.questions[self.question_actuelle]
            self.label_question.setText(f"Question {self.question_actuelle + 1}/{len(self.questions)}:\n{question['question']}")
            
            for i, option in enumerate(question['options']):
                self.boutons_reponses[i].setText(option)
                self.boutons_reponses[i].setChecked(False)

            self.label_score.setText(f"Score: {self.score}/{self.question_actuelle}")
            
            
            self.demarrer_timer()# Démarrer le timer pour la nouvelle question
        else:
            self.arreter_timer()
            self.afficher_resultats()

    def verifier_reponse(self):
        if not any(bouton.isChecked() for bouton in self.boutons_reponses):
            QMessageBox.warning(self, "Attention", "Veuillez sélectionner une réponse!")
            return

        # Arrêter le timer
        self.arreter_timer()

        question = self.questions[self.question_actuelle]
        reponse_selectionnee = self.groupe_reponses.checkedId()

        if reponse_selectionnee == question['correct']:
            self.score += 1
            QMessageBox.information(self, "Bravo!", "Bonne réponse!")
        else:
            reponse_correcte = question['options'][question['correct']]
            QMessageBox.information(self, "Dommage!",f"Mauvaise réponse. La bonne réponse était:    {reponse_correcte}")

        self.question_actuelle += 1
        self.afficher_question()

    def afficher_resultats(self):
        QMessageBox.information(self, "Résultats", 
            f"Quizz terminé!\nVoici votre score : {self.score}/{len(self.questions)}")
        
        self.afficher_accueil()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Fenetre()
    window.show()
    sys.exit(app.exec_())