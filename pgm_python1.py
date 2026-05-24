# Mon premier programme : Générateur de fiche produit
print("--- BIENVENUE SUR L'ÉDITEUR DE MAILLOTS ---")

# On récupère les informations
equipe = input("Nom de l'équipe : ")
joueur = input("Nom du joueur : ")
numero = input("Numéro : ")
prix = 85  # Prix fixe en euros

# On affiche le résultat de manière stylée
print("\n" + "="*30)
print(f"FICHE PRODUIT : {equipe.upper()}")
print("="*30)
print(f"Modèle : {joueur}")
print(f"Flocage : n°{numero}")
print(f"Prix total : {prix}€")
print("="*30)
print("Statut : Prêt à être ajouté sur GitHub !")