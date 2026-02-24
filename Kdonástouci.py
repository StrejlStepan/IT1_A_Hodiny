import random 
unik = False
pokusy = 3
cislo=str(random.randint(100, 999))
while pokusy > 0 and not unik:
    print("máš", pokusy, "pokusy")
    print("1 - Prohledat stul")
    print("2 - zkusit otevřít dveře")
    print("3 - podívat se pod koberec\n")

    volba = input("co uděláš ?")

    if volba == "1":
        print ("našel jsi kod")
        print(cislo)
    elif volba == "2":
        kod=input("zadejte kod")
        if kod == cislo:
            unik=True
        else:
            print("špatný kod")
            pokusy=pokusy-1    
    elif volba == "3":
        print ("nic tu není")
    else:
        print ("neplatná možnost")
 
if unik == True:
    print("unikl jsi")
else:
    print("prohrál jsi")
