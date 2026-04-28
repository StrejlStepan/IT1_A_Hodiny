

nums = [0]
for i in range(1,11):
    nums.append(i)
print(nums)
while True:

    a = int(input("ktery prvek chcete první vyměnit?"))
    b = int(input("ktery druhy chcete vymenit?"))
    
    if a!=b and a>=0 and b >=0 and a < len(nums) and b < len(nums):
     break
pom = nums[a]
nums[a] = nums[b]
nums[b] = pom 

nums[a], nums[b] = nums[b],nums[a]
print(nums)