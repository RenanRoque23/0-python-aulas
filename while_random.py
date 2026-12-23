"""Vamos Melhorar aquele jogo! 

No mesmo programa, vamos deixar o usuário escolher de 1 até qual número podemos adivinhar.

Além disso, o usuário dirá a quantidade de chances para acertar o número.

Também vamos gerar um número aleatório para o jogador tentar acertar. 

Se acabarem as chances dele, use um print para dizer isso.

Utilize também import random, random.randint() e or ou and"""

import random

minimo = int(input("Qual é o menor número misterioso possível? "))

maximo = int(input("Qual é o maior número misterioso possível? "))

while maximo < minimo:
    print("Número máximo inválido, tente novamente: ")
    maximo = int(input("Qual é o maior número misterioso possível? "))

chances = int(input("Qual é a quantidade de chances para acertar o número misterioso? "))

while chances < 1:
    print("Número deve ser maior que 0, tente novamente: ")
    chances = int(input("Qual é a quantidade de chances para acertar o número misterioso? "))

numero_secreto = random.randint(minimo, maximo)

tentativa = 0

while tentativa != numero_secreto and chances > 0:

    tentativa = int(input(f"Tente acertar o número de {minimo} à {maximo}: "))

    if tentativa > maximo or tentativa < minimo:
        print(f"O número colocado não está entre os números {minimo} e {maximo}")

    elif tentativa > numero_secreto:
        print("O número secreto é menor que isso")

    elif tentativa < numero_secreto:
        print("O número secreto é maior que isso")

    chances -= 1

    print(f"Chances restantes: {chances}.")

if tentativa == numero_secreto:
    print(f"Acertou, o número misterioso era {numero_secreto}.")
else:
    print(f"Chances excedidas, o número misterioso era {numero_secreto}.")


