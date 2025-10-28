def numeros_pares():
    for i in range(0, 20, 2):
        yield i

for n in numeros_pares():
    print(n)

