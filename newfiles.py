import os
n = int(input('what is the range: '))
m = 0
os.chdir("D:\\Trial")
for i in range(n):
    m+=1
    f= open(f'{m}.txt' , 'w')
    f.write(f"this is {m} numbered file")
    f.close()
print(os.getcwd())

