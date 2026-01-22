# reprise de l'atelier 11

liste_des_depenses = []

def Ajouter_une_depense():
    montant_saisis = int(input("Entrer un montant : "))
    categorie_donne = input("Entrer la categorie : ")
    description_fait = input("Entrer une description : ")

    depense = {
        "montant": montant_saisis,
        "categorie": categorie_donne,
        "description": description_fait
    }

    liste_des_depenses.append(depense)
    print("Depense ajoutée ")


def Afficher_liste_depenses():
    if liste_des_depenses == []:
        print("Aucune depense enregistrée")
    else:
        for depense in liste_des_depenses:
            print(depense)
        print()


def total_depenses():
    total = 0 
    for depense in liste_des_depenses:
        total = total + depense["montant"]

    print("Total des dépenses :", total, "\n")


def depense_categorie():
    """fonction qui permet de rechercher une depense par categorie"""
    categorie = input("Entrer la categorie à afficher : ")
    trouve_c = False

    for depense in liste_des_depenses:
        if depense["categorie"] == categorie:
            print(depense)
            trouve_c = True

    if trouve_c == False:
        print("Aucune depense pour cette categorie\n")
    else:
        print()


# main
while True:
    print(".....Choisissez une option.....")
    print("1. Ajouter une depense")
    print("2. Afficher la liste de toutes les dépenses")
    print("3. Afficher le total des dépenses")
    print("4. Afficher les dépenses par categorie")
    print("5. Quitter")

    choix = input("Votre choix : ")

    if choix == '1':
        Ajouter_une_depense()
    elif choix == '2':
        Afficher_liste_depenses()
    elif choix == '3':
        total_depenses()
    elif choix == '4':
        depense_categorie()
    elif choix == '5':
        print("Fin du programme")
        break
    else:
        print("Choix invalide\n")
