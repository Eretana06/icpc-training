t = int(input())

for _ in range(t):
    x = int(input())

    mejor = x
    cargas = 0

    while cargas < mejor:
        vida = x
        poder = 1 + cargas
        movimientos = cargas

        while vida > 0 and movimientos < mejor:
            vida -= poder
            movimientos += 1

            if poder > 1:
                poder -= 1

        if vida <= 0:
            mejor = min(mejor, movimientos)

        cargas += 1

    print(mejor)
