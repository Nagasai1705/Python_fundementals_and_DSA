fp_to_read=open("file_one.txt", "r")
l= fp_to_read.read(0)
Str=l
print(l)
while l!='':
    l=fp_to_read.readline()
    Str=Str+l
print(Str)
fp_to_read.close()
