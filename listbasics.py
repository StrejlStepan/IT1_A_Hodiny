mylist = ["pomeranč", "jablko","citron","kumqat","papaja"]
print(mylist)
print(len(mylist))
print(mylist[2])
print(mylist[-1])

duplist = mylist[2:5]
print(duplist)
if "jablko" in mylist:
    print("jablko tam je")

mylist[2]= "samice"
print(mylist)

mylist.append("mango")
print(mylist)
mylist.insert(1,"banan")
print (mylist)

mylist2 = ["paprika","mrkev","okurka"]
mylist.extend(mylist2)
print(mylist)

mylist.remove("kumqat")
print(mylist)

mylist.pop(2)
print(mylist)

print(mylist2)
mylist2.clear()
print(mylist2)

del mylist2

for i in mylist:
    print(i)

for i in range(len(mylist)):
    print(mylist[i])

abeceda = ["A","F","C","D"]
abeceda.sort()
print(abeceda)

abeceda.sort(reverse=True)
print(abeceda)

print(mylist)
mylist.sort()
print(mylist)

mylist.sort(key=str.lower)
print(mylist)

nums = [100,50,65,82,23]
nums.sort()
print(nums)
nums.reverse()
print(nums)

mylist2 = mylist

print(mylist)
print(mylist2)
mylist2[0] = "malina"
print(mylist2)
print(mylist)

copylist = mylist.copy()
copylist[0] = "ořech"
print(mylist)
print(copylist)