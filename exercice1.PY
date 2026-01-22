#NOMBRE PREMIER
verifier=True
n=int(input("Entrer un nombre "))
for i in range (2,(n-1)):
    if n % i == 0:
        verifier= False   
if  verifier == False:
        print("nombre est pas premier") 
else:
        print("nombre premier")

