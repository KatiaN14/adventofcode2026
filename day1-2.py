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

numero = occurances.index(1)
print(numero)
#250

occurances = occurances[0:250] + occurances[251:]

numero = occurances.index(1)
print(numero)
#384

occurances = occurances[0:383] + occurances[384:]

numero = occurances.index(2)
print(numero)
#382 

print(250*384*382)

