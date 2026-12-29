f = open("day6.txt")

file_path = 'day6.txt'

ocurrencies = [0] * 2050

for i in range(1571):
    linea = f.readline()
    separados = linea.split("-")
    segundos = separados[1]
    segundos = segundos.split(",")
    n = len(segundos)
    ocurrencies[int(separados[0])] = int(ocurrencies[int(separados[0])]) + 1*n
    for j in range (n):
        #print(linea)
        ocurrencies[int(segundos[j])] = ocurrencies[int(segundos[j])] + 1
    
for k in range (2050):
    #print(ocurrencies[k])
    if(ocurrencies[k]<4):
        ocurrencies[k] = 0
        #print("frontera eliminada")

ocurrenciess = [0] * 2050
        
for g in range(19):
    f = open("day6.txt")
    file_path = 'day6.txt'
    for i in range(1571):
        linea = f.readline()
        separados = linea.split("-")
        segundos = separados[1]
        segundos = segundos.split(",")
        n = len(segundos)
        x=0
        if(ocurrencies[int(separados[0])]!=0):
            for j in range (n):
                if(ocurrencies[int(segundos[j])] != 0):
                    ocurrenciess[int(segundos[j])] = ocurrenciess[int(segundos[j])] + 1
                    x = x + 1
                    #print("aqui")
            ocurrenciess[int(separados[0])] = ocurrenciess[int(separados[0])] + 1*x
        
    for k in range (2050):
        #print(ocurrencies[k])
        if(0<ocurrenciess[k]<4):
            ocurrenciess[k] = 0
            #print("less")
            
    ocurrencies = ocurrenciess
    ocurrenciess = [0] * 2050



print(ocurrencies)
maximo = max(ocurrencies)
print(ocurrencies.index(maximo))
