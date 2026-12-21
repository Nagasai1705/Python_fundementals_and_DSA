n=int(input("Enter the value: "))
for i in range(0,n):
    for j in range(n-i):
        print(" ",end=" ")
    for k in range(n-(n-i)+1):
        print("*",end=" ")
    print()