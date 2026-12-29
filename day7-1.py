f = open("day6.txt")

file_path = 'day6.txt'

separado = []

corx = 0
cory = 0

for i in range(823):
    linea = f.readline()
    linea = linea.split(" is ")
    separado.append(linea)

path = []
busco = "TVC"
busco2 = ""
found = False
def buscar(busco, corx, cory):
    while(not found):
        for i in range(823):
            if(separado[i][0] == busco) or (separado[i][0]+"\n" == busco):
                text = separado[i][1]
                if("at" in text):
                    path.append(separado[i])
                    text = text.split(" ")
                    numeros = text[1].split(",")
                    corx = numeros[0]
                    cory = numeros[1]
                    print(corx, cory)
                    return numeros
                elif("between" in text):
                    path.append(separado[i])
                    text = text.split(" ")
                    busco = text[1]
                    num1 = buscar(busco, corx, cory)
                    busco2 = text[3]
                    num2 = buscar(busco2, corx, cory)
                    x = (int(num1[0]) + int(num2[0]))/2
                    y = (int(num1[1]) + int(num2[1]))/2
                    corx = x
                    corx = y
                    print(corx, cory)
                    return [x,y]
                elif("from" in text):
                    path.append(separado[i])
                    text = text.split(" ")
                    busco = text[2]
                    nums = text[0]
                    nums = nums.split(",") 
                    nodo = buscar(busco, corx, cory)
                    x = int(nodo[0]) + int(nums[0])
                    y = int(nodo[1]) + int(nums[1])
                    corx = x
                    cory = y
                    print(corx, cory)
                    return [x,y]

resultado = buscar("DWPWBJ", 0, 0)

for paso in path:
    print(paso)

print(resultado)

