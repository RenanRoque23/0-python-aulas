"""Vamos desenvolver um sistema para avaliar candidatos para uma vaga de emprego. O candidato só será contratado se:
Tem mais de 18 anos e
Tem experiência na área e
Não possui antecedentes criminais
Se o candidato não tem experiência, mas tem pelo menos ensino superior completo ou foi indicado por alguém da empresa e não tem antecedentes 
então será chamado para uma entrevista.
Em todos os outros casos, o candidato será rejeitado.
Dica: Use variáveis, input, print, int, if, elif, else, and, or, not e símbolos"""
idade = int(input("idade: "))
experience = input("tem experiencia? (sim ou nao) ")
antecedentes = input("tem antecedentes criminais? (sim ou nao) ")
ensino = input("tem ensino superior completo? (sim ou nao) ")
indicacao = input("foi indicado por alguem da empresa? (sim ou nao) ")

if idade >= 18 and experience == "sim" and (not (antecedentes == "sim")):
    print("você foi contratado")
elif (idade >= 18 and(not (antecedentes == "sim"))) and (ensino == "sim" or indicacao == "sim"):
    print("você será chamado para uma entrevista")
else:
    print("você não se encaixa na vaga")
