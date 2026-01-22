# nombre paire
nombre_paire = []
totale=0
nombre = int(input("entrer un nombre: "))
for i in range (1,nombre):
    if i >0 and i%2 == 0:
        nombre_paire.append(i) 
for a in range(len(nombre_paire)):
 totale =  totale + nombre_paire[a]
print("la somme des nombres paires est de: ", totale)
