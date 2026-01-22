#pointage 
#COMMENT LE FAIRE AVEC JSON

absent=[]
present=[]
liste_eleve=[]


def Ajouter_un_aprenant():
    nom = (input("Entrer le nom : "))
    prenom = input("Entrer le prenom : ")
    promotion = input("Entrer la promotion: P ")
    identifiant = input("Entrer l'identifiant:  ")


    aprenant= {
        "nom":nom,
        "prenom": prenom,
        "promotion": promotion,
        "identifiant": identifiant

    }

    liste_eleve.append(aprenant)

    print("Eleve ajouté")

def Pointage_des_aprenants():
    for aprenant in liste_eleve:
        print(f"Nom: {aprenant['nom']} {aprenant['prenom']}")
        option = input("Present (1) ou Absent (0): ")
        
        if option == '1':
            present.append(aprenant)
        elif option == '0':
            absent.append(aprenant)
        else:
            print("Informations incorrectes")



def Afficher_la_liste_des_presents():
    print("Liste des presents:")
    for aprenant in present:
        print(f"{aprenant['nom']} {aprenant['prenom']}")
    if not present:
        print("Aucun aprenant present.")

def Afficher_la_liste_des_absents():
    """Affiche la liste des absents"""
    print("Liste des absents:")
    for aprenant in absent:
        print(f"{aprenant['nom']} {aprenant['prenom']}")
    if not absent:
        print("Aucun aprenant absent.")



def statistique_de_presence():
    """Donne les statistiques sur les absents et les présents"""
    total = len(liste_eleve)
    total_present = len(present)
    total_absent = len(absent)

    if total > 0:
        pourcentage_present = (total_present / total) * 100
        pourcentage_absent = (total_absent / total) * 100
    else:
        pourcentage_present = 0
        pourcentage_absent = 0

    print(f"Total des aprenants: {total}")
    print(f"Total des presents: {total_present} ({pourcentage_present:.2f}%)")
    print(f"Total des absents: {total_absent} ({pourcentage_absent:.2f}%)")


while True:
    print(".....Choisissez une option.....")
    print("1. Ajouter un aprenant")
    print("2. Pointage des aprenants")
    print("3. Afficher la liste des presents")
    print("4. Afficher la liste des absents")
    print("5. Statistique de presence")
    print("6. Quitter")

    choix = input("Votre choix : ")

    if choix == '1':
        Ajouter_un_aprenant()
    elif choix == '2':
        Pointage_des_aprenants()
    elif choix == '3':
        Afficher_la_liste_des_presents()
    elif choix == '4':
        Afficher_la_liste_des_absents()
    elif choix == '5':
        statistique_de_presence()
    elif choix == '6':
        print("Fin du programme")
        break
    else:
        print("Choix invalide\n")
