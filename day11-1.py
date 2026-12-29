f = open("day11.txt")
acc = 2026

for i in range(178):
    x = False
    l = f.readline()
    sep = l.split(" ")
    if(len(sep) == 9):
        if((sep[7] == ">") and (acc > int(sep[8]))):
            x = True
        if((sep[7] == "<") and (acc < int(sep[8]))):
            x = True
    else:
        x = True
    if(x):
        if(sep[3] == "+"):
            acc = acc + int(sep[4])
        else:
            acc = int(sep[2]) - acc

print(acc)