#file operations using one file and "r" mode only.
'''fp_to_read=open("file_one.txt", "r")
l= fp_to_read.read(0)
Str=l
print(l)
while l!='':
    l=fp_to_read.readline()
    Str=Str+l
print(Str)
fp_to_read.close()'''

#file operations using two files and both "r" and "w" modes.
"""fp_to_read=open("file_one.txt","r")
fp_to_write=open("file_two.txt","w")
l= fp_to_read.read(1)

while l!="":
    fp_to_write.write(l)
    l= fp_to_read.readline(1)
fp_to_read.close()
fp_to_write.close()

fp_to_read=open("file_two.txt","r")
l=fp_to_read.readline(1)
Str=l
while l!="":
    l=fp_to_read.readline(1)
    Str=Str+l
print(Str)
fp_to_read.close()"""

#counting the spaces using one file and "r" mode only.
'''fp_one=open("file_one.txt","r")
line=''
line=fp_one.readline()
space=0
while line!="":
    for i in range(0,len(line)):
        if (line[i]==" "):
            space=space+1
    line=fp_one.readline()
print("Number of spaces: ",space)  '''

#reading binary files using "r" and "rb" modes.
import os
fp=open("PPP.png","rb",)
print(fp.read())
  
