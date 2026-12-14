f = open("day2-1.txt")
ruta = f.readline()
ruta = "r" + ruta
print(ruta)

pattern = "roygbv"
steps = 0

for i in range(1,1021):
    x = ruta[i-1]
    match x:
        case "r":
            inicio = 1
        case "o":
            inicio = 2
        case "y":
            inicio = 3
        case "g":
            inicio = 4
        case "b":
            inicio = 5
        case "v":
            inicio = 6
        case _:
            print("error/fin")
            break
    next = ruta[i]
    match next:
        case "r":
            next = 1
        case "o":
            next = 2
        case "y":
            next = 3
        case "g":
            next = 4
        case "b":
            next = 5
        case "v":
            next = 6
        case _:
            print("error/fin")
    d = next - inicio
    if(d>0):
        steps += d
    else:
        steps = steps + 6 + d

print(steps)
