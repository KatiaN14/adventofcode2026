def reconstruct(mapa):
    n = len(mapa[0])
    for i in range(140):
        for j in range(n):
            if(mapa[i][j] == "."):
                if(i==0):
                    if(mapa[i][j+1] == "#"):
                        mapa[i][j] = "7"
                    if(mapa[i][j-1] == "#"):
                        mapa[i][j] = "F"
                    #7..
                    #F..
                    #L..
                    #J..
                if(j==0):


    return 0


def contar(mapa):
    return 0

f = open('day9.txt', 'r')
mapa = []
for i in range(140):
    x = (f.readline())
    mapa.append(x)

construido = reconstruct(mapa)

