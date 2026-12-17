values= input("Enter the values: ").split(" ")
num=[]
for i in values:
    num.append(i)
#nums=[]
nums= set(values)
len_v=len(num)
len_n=len(nums)

if len_v!=len_n:
    print("True.")
else:
    print("False.")

'''for i in values:
    if i not in nums:
        nums.append(i)
    else:
        print("True.")
        break
else:
    print("False.")'''


