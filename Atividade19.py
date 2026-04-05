num1 = int(input("insira um numero:"))
num2 = int(input("insira outro numero:"))

if (num1 == num2):
    print ("os numeros são iguais")
elif (num1 > num2):
    print ("o numero", num2, "e", num1, "são diferentes e tem uma diferença de", (num1 - num2))
else:
    print ("o numero", num1, "e", num2, "são diferentes e tem uma diferença de", (num2 - num1))
