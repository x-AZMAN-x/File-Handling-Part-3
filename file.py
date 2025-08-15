#Opening file 1
with open("file1.txt","r") as f1:
    data1 = f1.read()
#Opening file 2
with open("file2.txt","r") as f2:
    data2 = f2.read()
#Merging 2 files
data1 += "\n"
data1 += data2

print("Merging Two Files...")
with open("MergedFile.txt","w") as f:
    f.write(data1)