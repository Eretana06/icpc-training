t = int(input())

for _ in range(t):
    x = int (input())

    #Solo pierde si x es divisible entre 2, pero entre 4
    if x % 2 == 0 and x % 4 != 0:
        print("No")
    else:
        print("Yes")
