#Leemos cúantos casos de prueba hay
t = int(input())

for _ in range(t):
    n,k = map(int , input().split())

    #Leemos el arreglo
    a = list(map(int, input().split()))

    #Como los valores están entre 0 y n, neesitamos n + 1 posicioens
    frecuencias = [0] *  (n + 1)

    #Contamos las apariciones de cada número.
    for numero in a:
        frecuencias[numero] += 1

    disponibles = 0
    respuesta = 0

    #Intentamos formar grupos con máximo  0, luego 1, luego 2....
    for valor in range(n + 1):
        #Agregamos los elementos que tienen este valor.
        #Todos los disponibles ahora son menores o iguales a valor.
        disponibles += frecuencias[valor]

        #Para que el máximo sea valor, debe existir ese número.
        #Además, necesitamos al menos k elementos sin usar.
        if frecuencias[valor] == 0 or disponibles < k:
           break;

        #Formamos un grupo de k elementos, incluyendo uno igual a valor.
        disponibles -= k

       #Ya conseguimos todos los máximos desde 0 hasta el valor.
       #Por eso, el siguiente número que falta es valor + 1,
        respuesta = valor  + 1


    print(respuesta)
