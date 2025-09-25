n = int(input("Cantidad de números: "))

mayor = int(input("Número 1: "))


for i in range(2, n + 1):
    num = int(input(f"Número {i}: "))
    if num > mayor:
        mayor = num

print(mayor)