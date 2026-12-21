'''fp_to_read=open("file_one.txt", "r")
l= fp_to_read.read(0)
Str=l
print(l)
while l!='':
    l=fp_to_read.readline()
    Str=Str+l
print(Str)
fp_to_read.close()'''

fp_to_read=open("file_one.txt","r")
fp_to_write=open("file_two.txt","w")
l= fp_to_read.read(1)

while l!="":
    fp_to_write.write(l)
    l= fp_to_read.read(1)
fp_to_read.close()
fp_to_write.close()

fp_to_read=open("file_two.txt","r")
l=fp_to_read.read(1)
Str=l
while l!="":
    l=fp_to_read.read(1)
    Str=Str+l
print(Str)
fp_to_read.close()

