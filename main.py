from librairie.graphique.graphique_interface_tk import GraphiqueInterfaceTk
from enums.ecran_etat_enum import EcranEtat
from ecran.gestionnaire_etat_ecran import GestionnaireEtatEcran
from ecran.ecran_menu import EcranMenu
from ecran.ecran_regle import ReglesJeu
from ecran.ecran_parametres import Parametres
from ecran.ecran_jeu import EcranJeu
from ecran.ecran_progress import EcranProgress

# Initialisation de l'interface graphique
graphique = GraphiqueInterfaceTk()

# Initialisation du gestionnaire d'états d'écran
gestionnaire_etat_ecran = GestionnaireEtatEcran()

# Création et ajout des différents écrans au gestionnaire d'états d'écran
menu_principale = EcranMenu(graphique, gestionnaire_etat_ecran)
gestionnaire_etat_ecran.ajouter_ecran(EcranEtat.MENU, menu_principale)

view_regle = ReglesJeu(graphique, gestionnaire_etat_ecran)
gestionnaire_etat_ecran.ajouter_ecran(EcranEtat.REGLE_JEU, view_regle)

view_parametre = Parametres(graphique, gestionnaire_etat_ecran)
gestionnaire_etat_ecran.ajouter_ecran(EcranEtat.PARAMETRES, view_parametre)

vue_progression = EcranProgress(graphique, gestionnaire_etat_ecran)
gestionnaire_etat_ecran.ajouter_ecran(EcranEtat.PROGRESS, vue_progression)

view_jeu = EcranJeu(graphique, gestionnaire_etat_ecran)
gestionnaire_etat_ecran.ajouter_ecran(EcranEtat.JEU, view_jeu)


#gestionnaire_etat_ecran.set_etat(EcranEtat.JEU)

# Affichage de l'état actuel du gestionnaire d'états d'écran
gestionnaire_etat_ecran.afficher_etat()
