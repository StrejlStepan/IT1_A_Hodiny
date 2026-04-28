while True:

    x = int(input("zadejte číslo"))
    y= int(input("zadejte číslo"))
    
    print("1. součet \n2. součin \n3. rozdíl \n4.podíl")
    operace = input("vyberte číslo operace, kterou chcete provést.")

    match operace:
        case 1:
            součet=x+y
            print(součet) 
        case 2:
            součin=x-y
            print(součin)
        case 3:
            rozdíl=x*y
            print(rozdíl)
        case 4:   
            if y == 0:
            print("nelze delit nulou")
        else:
            podíl=x/y
            print(podíl)
    konec= input("chcete ukončit program Y/N")
    if konec.lower == "Y":
        break
