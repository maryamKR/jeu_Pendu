import random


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
    while True:
        liste_mots = ["PYTHON", "AGADIR", "ORDINATEUR", "ECOLE"]

        mot_machine = choisir_mot(liste_mots)
        mot_joueur = cree_mot_joueur(mot_machine)

        max_tentative = len(mot_machine) * 2
        tentative = 0

        while mot_machine != mot_joueur and tentative < max_tentative:
            print("Le pendu : ", mot_joueur)
            print(f"Essai numero {tentative + 1} / {max_tentative}")

            lettre = demande_lettre()
            nouveau = devoile_lettre(lettre, mot_joueur, mot_machine)


            if nouveau != mot_joueur:
                mot_joueur = nouveau
                tentative += 1

        if mot_joueur == mot_machine:
            print(f"\nBravo ! vous avez trouvez le mot : {mot_machine} en {tentative} coups")
        else:
            print(f"\nDesole : vous avez perdu en cherchant le mot : {mot_machine}")

        rejouer = input("voulez-vous rejouer (o/n) : ")
        if rejouer == "n":
            break


lependu()



