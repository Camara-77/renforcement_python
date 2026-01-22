#validité du mot de passe
mot_de_passe=input("Entrer votre mot de passe")
if len(mot_de_passe)<8 :
    print("mot de passe trop court")
else:
    print("mot de passe valide")