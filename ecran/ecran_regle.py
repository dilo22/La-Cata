import tkinter as tk
from ecran.gestionnaire_etat_ecran import GestionnaireEtatEcran
from librairie.graphique.graphique_interface import GraphiqueInterface
from ecran.ecran import Ecran
from element.gestionnaire_commentaires import GestionnaireCommentaire


class ReglesJeu(Ecran):
    def __init__(self, graphique: GraphiqueInterface, gestionnaire_etat_ecran: GestionnaireEtatEcran) -> None:
        self.graphique = graphique
        self.gestionnaire_etat_ecran = gestionnaire_etat_ecran
        self.fenetre = None  # Initialisé dans `initialiser_interface`

    def initialiser_interface(self):
        # Crée `Toplevel` uniquement si `self.fenetre` n'existe pas ou a été détruit
        if self.fenetre is None or not self.fenetre.winfo_exists():
            self.fenetre = tk.Toplevel()
            self.fenetre.title("Règles du jeu")
            self.fenetre.geometry("1000x500")
            self.fenetre.iconbitmap("images/icone.ico")

            # Appeler une méthode pour ajouter les éléments dans la fenêtre
            self.ajouter_elements()

    def ajouter_elements(self):
        # Ajoute les widgets dans `self.fenetre`
        self.ajouter_titre("Règles du jeu", "Helvetica", 18, "bold")
        self.canvas = tk.Canvas(self.fenetre)
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        scrollbar = tk.Scrollbar(self.fenetre, command=self.canvas.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Configurer la barre de défilement
        self.canvas.configure(yscrollcommand=scrollbar.set)
        self.canvas.bind_all("<MouseWheel>", lambda event: self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units"))

        # Conteneur principal pour les règles
        self.regles_container = tk.Frame(self.canvas)
        self.regles_container.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))

        self.canvas.create_window((0, 0), window=self.regles_container, anchor=tk.NW)

        # Ajouter les sections de règles
        self.ajouter_niveau("Contexte du jeu", """
        Objectif : Le joueur incarne un seigneur qui doit gérer son fief pour le faire prospérer. Le fief est composé de villages, de terres, et de roturiers. 
        Le but est d’augmenter les ressources, de maintenir la population satisfaite, et de répondre aux événements pour éviter les révoltes et les guerres.
        """)
        self.ajouter_niveau("Personnages et Classes Sociales","""
        1. Roturiers : Paysans et artisans qui produisent des ressources. Ils peuvent vendre ou acheter des ressources et paient des impôts au seigneur.
        - Paysans : Ont une faible production et ne disposent pas d’argent initialement.
        - Artisans : Disposent d’un petit capital et produisent plus que les paysans.
        2. Nobles : Possèdent des terres et administrent les villages. Ils prélèvent des impôts sur les roturiers et peuvent vassaliser d’autres nobles. Ils ont aussi des obligations militaires.
        3. Ecclésiastiques : Membres du clergé qui apportent des bénéfices spirituels et matériels aux villages (augmentation de la production, amélioration de l’humeur, etc.). Ils vivent de la dîme.
        """)

        self.ajouter_niveau("Organisation du Fief", """
        1. Fief : Un territoire comprenant plusieurs types de terres (plaines, forêts, montagnes, lacs) qui influent sur les ressources.
        2. Village : Composé de roturiers et souvent d’un ecclésiastique. Il bénéficie des ressources des terres environnantes.
        """)

        self.ajouter_niveau("Déroulement de la Partie", """
        Chaque partie est divisée en tours avec les étapes suivantes :

            1. Événements : Un événement aléatoire (positif ou négatif) est tiré. Exemple : récolte abondante, famine, épidémie.
            2. Actions des nobles : Le seigneur et les autres nobles agissent dans un ordre aléatoire, en construisant des villages, recrutant des soldats, déclarant la guerre, etc.
            3. Réactions : Déclenchement de guerres ou de révoltes si des conditions sont remplies.
            4. Fin du tour : Production et consommation des ressources, vieillissement des personnages, et naissance de nouveaux roturiers.
        """)

        self.ajouter_niveau("Types d'Événements", """
        . Positifs : Récolte abondante, immigration, vassalisation d’un noble.
        . Négatifs : Famines, épidémies, pillages, incendies.
        """)

        self.ajouter_niveau("Actions Disponibles", """
        1. Immigration : Attirer des paysans ou artisans dans un village.
        2. Construction d’une église : Améliorer l’humeur et la production avec l’arrivée d’un ecclésiastique.
        3. Vassalisation : Offrir des ressources pour rallier un autre noble.
        4. Impôt : Collecter des ressources auprès des roturiers pour financer le fief.
        5. Recrutement de soldats : Augmenter la défense ou préparer une guerre.
        6. Déclaration de guerre : Le seigneur peut attaquer ou être attaqué par d’autres nobles.
        """)

        self.ajouter_niveau("Fin de Partie", """
        La partie peut se terminer :
            . En cas de défaite militaire.
            . Si le seigneur perd tous ses villages à cause des révoltes ou des guerres.
        """)
    def ajouter_titre(self, texte: str, police: str, taille: int, style: str):
        # Vérifie si `self.fenetre` est valide
        if self.fenetre and self.fenetre.winfo_exists():
            titre = tk.Label(self.fenetre, text=texte, font=(police, taille, style))
            titre.pack(pady=10)

    def ajouter_niveau(self, titre: str, texte: str):
        # Vérifie si `self.regles_container` est valide avant d'ajouter le widget
        if self.regles_container and self.regles_container.winfo_exists():
            niveau = tk.LabelFrame(self.regles_container, text=titre, padx=10, pady=10)
            niveau.pack(padx=10, pady=10, fill="both", expand=True)

            label_niveau = tk.Label(niveau, text=texte, justify="left")
            label_niveau.pack(anchor="w", padx=10, pady=5)
            return niveau
    def afficher(self):
        self.graphique.ouvrir_fenetre(self.fenetre)