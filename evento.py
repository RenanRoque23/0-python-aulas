"""Vamos criar um sistema de controle de entrada para um evento! As Regras são:

A entrada é permitida se a pessoa tem idade maior ou igual a 18 anos e tem ingresso.

Se a pessoa tem menos de 18 anos, só pode entrar com autorização dos pais e ingresso.

Pessoas com idade menor que 12 anos não podem entrar de jeito nenhum

Se a pessoa disser que está na lista VIP, pode entrar mesmo sem ingresso.

Caso contrário, a entrada deve ser negada.

Dica: Use variáveis, input, print, int, if, elif, else, and, or e símbolos"""

idade = int(input("idade: "))

if idade < 12:
    print("sua idade não corresponde à idade mínima deste evento.")
else:
    ingresso = input("tem ingresso? (sim ou nao): ")
    if ingresso == "sim":
        if idade < 18:
            autorizado = (input("está autorizado(a) pelos pais ou responsáveis?: "))
            if autorizado == "sim":
                print("autorizado para o menor de idade ir ao evento")
            else:
                print("nao autorizado para o menor de idade ir ao evento pela falta de autorizacao")
        else:
            print("autorizado para ir ao evento")
    else:
        vip = input("está no grupo vip? (sim ou nao): ")
        if vip == "sim":
            if idade < 18:
                autorizado = (input("está autorizado(a) pelos pais ou responsáveis?: "))
                if autorizado == "sim":
                    print("autorizado para o menor de idade ir ao evento")
                else:
                    print("nao autorizado para o menor de idade ir ao evento pela falta de autorizacao")
            else:
                print("autorizado para ir ao evento")
        else:
            print("nao autorizado para ir ao evento pela falta de ingresso e presença na lista vip")
        




"""vip = input("está no grupo vip? (sim ou nao): ")"""