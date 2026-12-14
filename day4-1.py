f = open("day4.txt")
codes = []
n = 0

for i in range(0,3954):
    code = f.readline()
    print(code)
    l = len(code)
    for j in range(0,l):
        if(code[j]=="?"):
            l = l - 1
    #caso de solo ? en la linea, solo necesitan una letra
    if (l<3):
        n += 1

print(n)

