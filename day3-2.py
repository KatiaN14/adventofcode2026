f = open("day3-1.txt")
#f = open("prueba.txt")
posiciones = []
found = 0
error = 0

l = 141

#original range 141
for i in range(0,l):
    map = f.readline()
    #print(map)
    for j in range(0, l):
        if(map[j]) == "#":
            posiciones.append([i,j])

n = len(posiciones)

for i in range(0,n-1):
    actual = posiciones[i]
    for j in range(i+1,n):
        next = posiciones[j]
        if(actual[0]==next[0]):
            d = next[1]-actual[1]
            try:
                posiciones.index([actual[0]+d,actual[1]])
                posiciones.index([next[0]+d,next[1]])
                found += 1
                print("cuadrado: ", actual, next)
            except:
                error += 1
        else:
            if(actual[1]<next[1]):
                x = next[0]-actual[0]
                y = next[1]-actual[1]
                try:
                    posiciones.index([actual[0]+y,actual[1]-x])
                    posiciones.index([next[0]+y,next[1]-x])
                    found += 1
                    print("rombo: ",actual, next)
                except:
                    error += 1
#print(error)
print(found)