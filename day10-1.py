f = open("contar.txt")
os = 0

for i in range(49):
    l = f.readline()
    for j in range(97):
        if(l[j] == "o"):
            os = os + 1

print(os)