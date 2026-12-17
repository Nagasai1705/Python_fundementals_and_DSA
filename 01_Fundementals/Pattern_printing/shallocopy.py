#lists
#shallow copy
a=[[10,11],[12,13],[14,15]]
b=a.copy()
b[0][1]=99
b[1]=[60,70]
print(b)
print(a)