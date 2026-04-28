tvar = input("čtverec nebo obdelník")
if tvar == "čtverec":

    a = int(input("zadejte stranu A"))
    y = input("obsah nebo obvod")
    if y == "obsah":
        konec = a*a
        print ("obsah je",konec)

    elif y == "obvod" :
        konec2 = 4*a
        print("vaš obvod je", konec2)
        

else:
    tvar == "obdelník"
    a = int(input("zadejte stranu A"))
    b = int(input("zadejte stranu B"))

y = input("obsah nebo obvod")
if y == "obsah":
    konec3 = a*b 
    print("obash je",konec3)

elif y == "obvod" :
        konec4 = 2*(a+b)
        print("vaš obvod je", konec4)