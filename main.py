nombres_positif = []
nombres_negatif = []
nombres_nuls = []

for i in range(5):
    print ("Entrez un nombre: ") 
    nombre=int(input("nombre saisis"))
    if nombre > 0:


        nombres_positif.append(nombre)
    elif nombre < 0:

        nombres_negatif.append(nombre)
    elif nombre == 0:

     nombres_nuls.append(nombre)


print ("les nombre Positifs sont au nombre de : ")
print(len(nombres_positif))
print ("les nombre Negatifs sont sont au nombre de: ")
print(len(nombres_negatif))
print ("les nombre nuls sont au nombre de: ")
print(len(nombres_nuls))

            

   
