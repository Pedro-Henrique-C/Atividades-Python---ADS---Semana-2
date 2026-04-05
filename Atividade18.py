num = int(input("informe um numero:"))

if (num == 0):
    print ("numero neutro")
elif (num %2 == 0):
    if (num >=1):
        print ("positivo e par")
    else:
        print ("negativo e par")
elif (num %2 == 1):
    if (num >=1):
        print ("positivo e impar")
    else:
        print ("negativo e impar")