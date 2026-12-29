# [1] [*6] [8] [0->5] [/3] [oct] [bksp] [1->9] [*7]

generados = []

def add1(x):
    suma = str(x) + "1"
    return int(suma)

def add8(x):
    suma = str(x) + "8"
    return int(suma)

def multiply6(x):
    return x * 6

def multiply7(x):
    return x * 7

def divide(x):
    return int(x // 3)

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

for i in range(1,1000):
    x = 0
    code = str(i)
    n = len(code)
    for j in range(n):
        if(code[j] == "1"):
            x = add1(x)
        elif(code[j] == "2"):
            x = add8(x)
        elif(code[j] == "3"):
            x = multiply6(x)
        elif(code[j] == "4"):
            x = multiply7(x)
        elif(code[j] == "5"):
            x = divide(x)
        elif(code[j] == "6"):
            x = replace05(x)
        elif(code[j] == "7"):
            x = replace19(x)
        elif(code[j] == "8"):
            x = bksp(x)
        elif(code[j] == "9"):
            x = oct(x)
    num = int(x)
    if(num not in generados):
        print(x)
        generados.append(x)

total = 0
for g in generados:
    total = total + g

print(total)

    




