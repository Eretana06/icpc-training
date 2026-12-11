n = int(input())

for _ in range(n):
    palabra = input().strip()

    if len(palabra) > 10:
        print(palabra[0] + str(len(palabra) - 2) + palabra[-1])
    else:
        print(palabra)
