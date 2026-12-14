f = open("day2-1.txt")
ruta = f.readline()

ruta = "r" + ruta

pattern = "roygbv"
steps = 0

r = 224*6
steps += 5
v = 123*6
steps += 5
b = 274*6
steps += 5
g = 104*6
steps += 4
o = 291*6

steps = steps + r + v + b + g + o

print(steps)
