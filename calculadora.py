import math
print("//////////////////////////////////////////////////////////////////////////")
print("bem-vindo a calculadora fodastica")
num1 = float(input("coloque o primeiro número: "))
coeficiente = input("coloque o coeficiente (+, -, *, /, **, sqrt): ")
num2 = float(input("coloque o segundo número: "))
if coeficiente == "+":
    resultado = num1 + num2
    print("O resultado da soma é:", resultado)
elif coeficiente == "-":
    resultado = num1 - num2
    print("O resultado da subtração é:", resultado)
elif coeficiente == "*":
    resultado = num1 * num2
    print("O resultado da multiplicação é:", resultado)
elif coeficiente == "/":
    resultado = num1 / num2
    print("O resultado da divisão é:", resultado)
elif coeficiente == "**":
    resultado = num1 ** num2
    print("O resultado da potenciação é:", resultado)
elif coeficiente == "sqrt":
    resultado = math.sqrt(num1)
    print("O resultado da raiz quadrada do primeiro número é:", resultado)
    print("//////////////////////////////////////////////////////////////////////////")