# Tic Tac Toe - Python

def afficher_grille(grille):
    for ligne in grille:
        print(" | ".join(ligne))
        print("-" * 5)

def verifier_victoire(grille, joueur):
    for i in range(3):
        if all(grille[i][j] == joueur for j in range(3)):
            return True
        if all(grille[j][i] == joueur for j in range(3)):
            return True
    if all(grille[i][i] == joueur for i in range(3)):
        return True
    if all(grille[i][2 - i] == joueur for i in range(3)):
        return True
    return False

grille = [[" "]*3 for _ in range(3)]
joueur = "X"

# (logique du jeu simplifiée)
