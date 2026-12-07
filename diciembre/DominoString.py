t = int(input())
for _ in range(t):
    n = int(input())

    s = input().strip()

    primera = s[0]
    contador = 0


    for letra in s:
        if letra == primera:
            contador += 1
        else:
            break
    print(contador)
