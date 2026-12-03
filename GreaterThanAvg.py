#Leemos la cantidad de elementos
n = int (input())

#Leemos los números y los guardamos en una lista.
numeros = list(map(int, input().split()))

#sum () suma todos los elementos de la lista.
total = sum(numeros)

#Todavia no hemos encontrado ningun mayor al promedio
contador = 0

#Revisamos cada número de la lista.
for numero in numeros:
    #Equivale comprobar: numero > total / n.
    if numero * n > total:
        #Encontramos uno que cumple: aumentamos el contador.
        contador += 1

#Mostramos cuántos números cumplen la condición.
print(contador)
