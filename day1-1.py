f = open("day1-1.txt")
numbers = []

for x in range(0, 2012):
    number = int(f.readline())
    numbers.append(number)

print(numbers)

occurances = a = [0] * 1000
for n in numbers:
    occurances[n] = occurances[n] + 1

print(occurances)

maximo = max(occurances)
print(maximo)
numero = occurances.index(7)
print(numero)

occurances = occurances [0:463] + occurances [464:]
maximo = max(occurances)
print(maximo)
numero = occurances.index(6)
print(numero)

occurances = occurances [0:636] + occurances [637:]
maximo = max(occurances)
print(maximo)
numero = occurances.index(6)
print(numero)

occurances = occurances [0:706] + occurances [707:]
maximo = max(occurances)
print(maximo) 

