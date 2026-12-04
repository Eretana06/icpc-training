t = int(input())

for _ in range(t):
    n = int(input())
    s = input().strip()

    cambios = 0

    if s[0] == "B":
        cambios += 1

    for i in range(1, n):
        if s[i] == s[i - 1]:
            cambios += 1
    print(cambios)
