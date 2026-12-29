def create(seed, n):
    if(len(seed)>=1607):
        with open('day8.txt', 'w+') as f:
            f.write(seed)
        return seed
    else:
        new = seed[n-1:]
        new = new[:n]
        new = new[::-1]
        seed = seed + new
        create(seed, n+1)

password = create("1234", 1)

f = open('day8.txt', 'r')
password = (f.read())


start = 1590
password = password[start:]
password = password[:16]
print(password)
    