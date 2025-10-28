def impares(lista):
    for n in lista:
        if n % 2 != 0:
            yield n

for i in impares([1, 2, 3, 4, 5, 6, 7]):
    print(i)
