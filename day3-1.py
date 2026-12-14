f = open("day3-1.txt")
#f = open("prueba.txt")
posiciones = []
found = 0
error = 0

#original range 141
for i in range(0,141):
    map = f.readline()
    #print(map)
    for j in range(0, 141):
        if(map[j]) == "#":
            posiciones.append([i,j])

n = len(posiciones)
for i in range(0,n-1):
    actual = posiciones[i]
    for j in range(1,n):
        if(j>i):
            next = posiciones[j]
            if(actual[0] == next[0]):
                a = actual[0]
                b = actual[1]
                c = next[1]
                d = c-b
                try:
                    posiciones.index([a+d,b])
                    posiciones.index([a+d,c])
                    print("found: ")
                    print(actual, next, [a+d,b], [a+d,c])
                    found += 1
                except:
                    error += 1
print(error)
print(found)