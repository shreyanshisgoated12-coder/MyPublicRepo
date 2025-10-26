import os
directory= input("enter the name of the directory: ")
os.chdir(directory)
n_txt=10
n_jpg=10
n_py=10
for i in os.listdir():
    i_split= i.split('.')
    if i_split[-1]=='txt':
        n_txt+=1
        os.rename(i , f"{n_txt}.txt")
    elif i_split[-1]=='png':
        n_png+=1
        os.rename(i , f"{n_png}.png")
    elif i_split[-1]=='jpg':
        n_jpg+=1
        os.rename(i , f"{n_jpg}.jpg")
