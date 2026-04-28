import random
while True:
    num = int(input("zadejte číslo mezi 1 až 6"))
    if 0 < num < 7:
        break
Pokus = 0 
while True:

    rand = random.randint(1,6)

    print(rand)

    Nahodne = random.randint(1,6)

    print(Nahodne)

    Pokus +=1

    if rand==Nahodne==num:
        break
print("konečne jsi to dal trvalo to jen", Pokus)