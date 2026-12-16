"""Vamos criar um jogo que pede ao usuário para adivinhar um número secreto entre 1 e 10.

O usuário deve digitar o número que ele está tentando adivinhar e o programa deve dizer se o número secreto é maior, menor ou se ele acertou.

O jogo deve continuar até o usuário acertar."""
numero_secreto = 2

tentativa = 0



while tentativa != numero_secreto:

    tentativa = int(input("Tente acertar o número de um à dez: "))

    if tentativa > 10 or tentativa < 1:
    
        print("O número colocado não está entre os números 1 e 10")

    elif tentativa > numero_secreto:
        print("O número secreto é menor que isso")

    elif tentativa < numero_secreto:
        print("O número secreto é maior que isso")

print("Acertou o número")


