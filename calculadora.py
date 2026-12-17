num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))
operacao = input("Escolha a operação (+, -, *, /, **): ")

if operacao == "+":
    print(f"{num1} + {num2} = {num1 + num2}")
elif operacao == "-":
    print(f"{num1} - {num2} = {num1 - num2}")
elif operacao == "*":
    print(f"{num1} * {num2} = {num1 * num2}")
elif operacao == "/":
    print(f"{num1} / {num2} = {num1 / num2}")
elif operacao == "**":
    print(f"{num1} ** {num2} = {num1 ** num2}")
else:
    print("Operação inválida")