#suma = 0
#for i in range(10000):
#    suma = suma + i

# [1] [*6] [8] [0->5] [/3] [oct] [bksp] [1->9] [*7]



generados = []

def add1(x):
    suma = str(x) + "1"
    return int(suma)

def add8(x):
    suma = str(x) + "8"
    return int(suma)

def replace05(x):
    tiempo = str(x)
    for i in range(0, len(tiempo)):
        if(tiempo[i] == "0"):
            if (i == len(tiempo)-1):
                tiempo = tiempo[:i] + "5"
            else:
                tiempo = tiempo[:i] + "5" + tiempo[(i+1):]
    return int(tiempo)

def replace19(x):
    tiempo = str(x)
    for i in range(0, len(tiempo)):
        if(tiempo[i] == "1"):
            if (i == len(tiempo)-1):
                tiempo = tiempo[:i] + "9"
            else:
                tiempo = tiempo[:i] + "9" + tiempo[(i+1):]
    return int(tiempo)

def bksp(x):
    n = str(x)
    n = n[:(len(n)-1)]
    if(n==''):
        return 0
    else:
        return int(n)

def oct(x):
    numero = ""
    while(x!=0):
        resto = x%8
        numero = str(resto) + numero 
        x = x//8
    if(numero==''):
        return 0
    else:
        return int(numero)

for i in range(1,1000000000): #9 ceros, hasta 999 999 999
    if((i%1000000)==0):
        print(i)
    x = 0
    code = str(i)
    n = len(code)
    for j in range(n):
        if(code[j] == "1"):
            if(x<1000):
                x = add1(x)
        elif(code[j] == "2"):
            if(x<1000):
                x = add8(x)
        elif(code[j] == "3"):
            if((x*6)<10000):
                x = x * 6
        elif(code[j] == "4"):
            if((x*7)<10000):
                x = x * 7
        elif(code[j] == "5"):
            x = x//3
        elif(code[j] == "6"):
            x = replace05(x)
        elif(code[j] == "7"):
            x = replace19(x)
        elif(code[j] == "8"):
            x = bksp(x)
        elif(code[j] == "9"):
            y = oct(x)
            if(y<10000):
                x = y
    num = int(x)
    if(num not in generados):
        print(x)
        generados.append(x)

total = 0
for g in generados:
    total = total + g

print(total)

    

#4985933
#17808653
#40318777 is too low

#49995000 is too much

#se quedo mucho rato quieto despues de 4905

#arranca a las 11:00


#42157336 is too low... y yo pensaba que era la respuesta correcta...