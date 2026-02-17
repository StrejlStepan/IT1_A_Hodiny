x = int (input("zadejte první číslo"))
y = int (input("zadejte druhé číslo"))
if x > y:
    print(x, "JE VĚTČÍ NEŽ" ,y) 
elif x==y:
    print(x, "se rovná" ,y) 
else:
    print(x,"je menší" ,y)