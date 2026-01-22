#batterie
pourcentage =int (input("enter la batterie de votre telephone"))
if pourcentage < 20:
    print("votre batterie est faible")
elif 20 < pourcentage < 80:
    print("votre batterie est moyenne")
else:
    print("votre batterie est pleine")