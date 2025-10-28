class Impares:
    def __iter__(self):
        for i in range(1, 21, 2):
            yield i

for n in Impares():
    print(n)
