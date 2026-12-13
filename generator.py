import random
import string

def generer_aleatoire(longueur, type_contenu):
    """
    Génère une chaîne aléatoire.

    Args:
        longueur (int): Le nombre de caractères (x).
        type_contenu (str): 'lettres', 'chiffres', ou 'mixte'.
    """

    if type_contenu == "lettres":
        # Comprend a-z et A-Z
        caracteres = string.ascii_letters
    elif type_contenu == "chiffres":
        # Comprend 0-9
        caracteres = string.digits
    elif type_contenu == "mixte":
        # Lettres + Chiffres
        caracteres = string.ascii_letters + string.digits
    else:
        return "Erreur : Type de contenu inconnu. Utilisez 'lettres', 'chiffres' ou 'mixte'."

    # La méthode random.choices sélectionne 'longueur' caractères au hasard
    # La méthode ''.join rassemble la liste en une seule chaîne de texte
    resultat = ''.join(random.choices(caracteres, k=longueur))

    return resultat

# --- Exemples d'utilisation ---

# 1. Générer 10 lettres
x_lettres = generer_aleatoire(1020, "lettres")
print(x_lettres)

# # 2. Générer 6 chiffres
# x_chiffres = generer_aleatoire(6, "chiffres")
# print(f"Chiffres aléatoires : {x_chiffres}")
#
# # 3. Générer 12 caractères mixtes (utile pour des IDs)
# x_mixte = generer_aleatoire(12, "mixte")
# print(f"Mélange aléatoire   : {x_mixte}")