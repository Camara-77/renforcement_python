liste_nombre=[]
for i in range(8):
    nombre = int(input("Entrer un nombre : "))
    liste_nombre.append(nombre)
print("voici les nombres superieur a 5")
for i in range (len(liste_nombre)): 
    if liste_nombre[i] > 5:

       print(liste_nombre[i]*2) 
    

