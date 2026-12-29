f = open("day4.txt")
codes = []
n = 0
contar = []

file_path = 'day4.txt'

def probar(code, loop):
    if("?" in loop):
        for i in range(len(loop)):
            if(loop[i] == "?"):
                l = 1
                while((l*len(loop)+i)<len(code)):
                    element = code[l*len(loop)+i]
                    if(element != "?" or element != " " or element != "\n"):
                        loop = loop[:i] + element + loop[i+1:]
                        break
                    else:
                        l += 1
                if(loop[i] == "?"):
                    loop = loop[:i] + "y" + loop[i+1:]
    bien = ["?", " ", loop[0], "\n"]
    if(code[0] not in bien):
        return -1
    for i in range(len(code)):
        pos = i%(len(loop))
        bien[2] = loop[pos]
        if(code[i] not in bien):
            return -1
    return len(loop)

for i in range(0,3954):
    letters = ""
    code = f.readline()
    cadena = 0
    #print(code)
    l = len(code)
    start = False
    start_pos = 0
    end_pos = 0
    for j in range(l):
        a = code[j]
        if(a==" "):
            break
        if(a!="?" and a!=" " and a!="\n"):
            letters = letters + code[j]
            if(not start):
               start_pos = j
               start = True
            end_pos = j
    diferentes = len(letters)
    #caso de solo una letra (porque solo hay ?, o solo contiene un tipo de letra)
    if (diferentes<2):
        n = n + 1
    else:
        hueco = code[start_pos:end_pos+1]
        if("?" not in hueco):
            cant = len(hueco)
            n = n + cant
        else:
            encontrado = False
            for k in range(1, len(hueco)):
                if(encontrado):
                    break
                for l in range(len(hueco)):
                    if(encontrado):
                        break
                    if ((l+k)>len(hueco)-1):
                        loop = hueco[l:]
                        recogido = len(loop)
                        loop = loop + hueco[:k+1-recogido]
                    else:
                        loop = hueco[l:l+k+1]
                    num = probar(code, loop)
                    if(num != -1):
                        n = n + num
                        encontrado = True    
        
print(n)

#8228 is not the right answer...debug!!

#3930 is too low 
#3950 is too low 
#4000 is too low
#4500...no se puede adivinar más, hay que esperar 5 minutos y ya no dice si es muy bajo o muy alto
