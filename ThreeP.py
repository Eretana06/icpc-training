#Leemos cuántos casos debemos resolver
t = int(input())

#Repetimos el proedimiento una vez por cada caso.

for _ in range(t):
    #input() lee una linea, por ejemplo "1,2 3",
    #split() separa el texto en : ["1","2", "3"];
    #map(int,...) convierte cada texto en un número entero.
    a,b,c = map(int, input().split())

    #Simulamos que el menor recibe una piedra
    # y el mayor entrega una.
    # "and" exige que ambas comparaciones sean verdaderas.
    if a + 1 == b and c - 1 == b:
        print("YES")
    else:
        print("NO")
