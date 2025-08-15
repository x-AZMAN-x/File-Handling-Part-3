with open("demo.txt","w") as f:
    f.write("Hello I Am Learning Python(File Handling).")

with open("demo.txt","r") as f:
    line = f.readlines()
    for l in line:
        word = l.split()
        print(word)

#Importing OS
import os
os.remove("file1.txt")
os.remove("file2.txt")
os.rmdir("DeletedFolder")