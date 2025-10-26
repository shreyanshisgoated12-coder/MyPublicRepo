class Vector:
    def __init__(self, i, j, k):
        self.i = i
        self.j = j
        self.k = k
    def __str__(self):
        return f"{self.i}i + {self.j}j + {self.k}k"
    def __add__(self,x):
        return Vector(self.i + x.i , self.j+x.j ,self.k+x.k)
r = Vector(2, 4, 6)
m = Vector(3, 5, 7)
print(r+m)
print("This is changed")