#doubler tous les elements
liste_nombre=[]
liste_double=[]
for i in range(8):
    nombre = int(input("Entrer un nombre : "))
    liste_nombre.append(nombre)
for i in range (len(liste_nombre)): 
    double = liste_nombre[i] * 2 
    liste_double.append(double)
print(liste_double)
