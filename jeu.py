import random
from queue import PriorityQueue


def choisir_mot(liste):
    return random.choice(liste)


def cree_mot_joueur(chaine):
    num = len(chaine)
    etoiles = num * "*"
    return etoiles


def demande_lettre():
    lettre = input("Choisir une lettre: ")
    while len(lettre) != 1 or not lettre.isalpha() or not lettre.isupper():
        print("La lettre doit etre comprise dans l'intervale [A-Z]")
        lettre = input("Choisir une lettre: ")
    return lettre



def devoile_lettre(lettre, mot_joueur, mot_machine):

    resultat = ""

    for i in range(len(mot_machine)):
        if mot_machine[i] == lettre:
            resultat += lettre
        else:
            resultat += mot_joueur[i]
    return resultat




def lependu():
        liste_mots = ["PYTHON", "AGADIR", "ORDINATEUR", "ECOLE", "LE"]

        mot_machine = choisir_mot(liste_mots)
        mot_joueur = cree_mot_joueur(mot_machine)

        max_tentative = 2 * len(mot_machine)
        print(max_tentative)
        tentative = 0

        while mot_machine != mot_joueur and tentative < max_tentative:
            print("Le pendu : ", mot_joueur)
            print(f"Essai numero {tentative + 1} / {max_tentative}")

            lettre = demande_lettre()
            nouveau = devoile_lettre(lettre, mot_joueur, mot_machine)


            mot_joueur = nouveau
            tentative += 1


        if mot_joueur == mot_machine:
            print(f"\nBravo ! vous avez trouvez le mot : {mot_machine} en {tentative} coups")
            return True
        else:
            print(f"\nDesole : vous avez perdu en cherchant le mot : {mot_machine}")
            return False



def afficher_score(score):
    print(f"Score actuel: {score}")


def joue_dependu():
    score = 0
    jouer = "oui"

    while jouer == "oui":
        gagne = lependu()

        if gagne:
            score += 10
        else:
            score -= 5
        afficher_score(score)

        jouer = input("\nVoulez-vous rejouer ? (oui/non) ").lower()

    print("\nScore final :", score)

joue_dependu()




