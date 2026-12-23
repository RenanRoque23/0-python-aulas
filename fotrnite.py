"""🎮 Atividade: Simulador de Batalha do Fortnite 🎮
Objetivo
Criar um programa em Python que simule uma partida simplificada de Fortnite, onde o jogador enfrenta inimigos, gerencia sua vida e tenta sobreviver até a vitória.

📋 Requisitos da Atividade
1. Menu Inicial
Exiba uma mensagem de boas-vindas temática do Fortnite (ex: "Bem-vindo à Ilha!")

Peça ao jogador para digitar seu nome de invocador (nickname)

Mostre uma mensagem personalizada usando o nome digitado

2. Sistema de Vida
O jogador começa com uma quantidade de vida (você escolhe, ex: 100)

O jogador também tem um escudo (você escolhe, ex: 50)

Crie uma forma de exibir a vida e o escudo atuais do jogador sempre que algo importante acontecer

3. Loop Principal do Jogo
Use um while para manter o jogo rodando enquanto o jogador estiver vivo

A cada rodada, o jogador deve poder escolher entre algumas ações (use input e if/elif/else)

Sugestões de ações:

Atacar o inimigo

Curar (recuperar vida)

Fugir (tentar escapar)

Ver status (mostrar vida, escudo e informações do inimigo)

4. Sistema de Inimigos
Use a biblioteca random para gerar inimigos com características aleatórias

Cada inimigo deve ter pelo menos:

Um nome ou tipo (ex: "Saqueador", "Chefe da Tempestade")

Uma quantidade de vida aleatória

Um dano de ataque aleatório

O inimigo também deve atacar o jogador (calcule o dano com random)

5. Sistema de Dano
Quando o jogador ataca, o dano deve ser calculado (pode usar random para variar)

O dano deve primeiro reduzir o escudo do inimigo/jogador antes de reduzir a vida

Exiba mensagens claras sobre o que aconteceu (ex: "Você causou 15 de dano ao Saqueador!")

6. Sistema de Cura
Ao escolher curar, o jogador recupera uma quantidade de vida (pode ser fixa ou aleatória)

Estabeleça um limite máximo de vida (não pode passar do máximo)

Considere limitar o número de curas disponíveis ou dar uma chance de falha (opcional)

7. Condições de Vitória e Derrota
Vitória: quando a vida do inimigo chegar a zero ou menos, exiba uma mensagem de vitória ("#1 Victory Royale!")

Derrota: quando a vida do jogador chegar a zero ou menos, exiba uma mensagem de eliminação ("Você foi eliminado!")

Após qualquer um dos dois, o loop deve terminar

8. Progressão (Opcional, mas recomendado)
Após derrotar um inimigo, o jogador pode enfrentar um novo inimigo (gerado aleatoriamente)

Você pode aumentar a dificuldade dos inimigos conforme o jogador avança (ex: inimigos mais fortes a cada rodada)

Exiba uma contagem de quantos inimigos o jogador já derrotou

9. Validações e Tratamento de Entradas
Verifique se o jogador digitou uma opção válida no menu (use if/elif/else)

Caso digite algo inválido, exiba uma mensagem de erro e peça novamente

Certifique-se de converter entradas numéricas com int ou float quando necessário

10. Mensagens Temáticas
Use mensagens divertidas e temáticas do Fortnite em todo o programa

Exemplos: "Tempestade se aproximando!", "Eliminou um adversário!", "Compartilhe a vitória!", "Você encontrou um baú!"

🎯 Desafios Extras (para quem quiser ir além)
Sistema de itens: crie uma forma de o jogador encontrar itens aleatórios (poções, armas) durante o jogo

Escolha de dificuldade: no início, pergunte ao jogador se quer jogar no modo Fácil, Médio ou Difícil, e ajuste os valores conforme a escolha

Contador de rodadas: mostre em qual rodada/round o jogador está

Mensagens de dano crítico: use random para dar uma chance de o ataque ser crítico (dano dobrado)

Sistema de "eliminações": conte quantos inimigos o jogador já derrotou e exiba no final

✅ Critérios de Sucesso
Seu programa estará completo quando:

□ Rodar sem erros
□ Permitir que o jogador interaja pelo menos com 3 ações diferentes
□ Tiver inimigos gerados aleatoriamente
□ Tiver sistema de vida e escudo funcionando
□ Tiver condições claras de vitória e derrota
□ Usar while, if/elif/else, random, input e print de forma adequada
□ As mensagens forem temáticas do Fortnite
Boa sorte, invocador! 🏆 Que a Tempestade esteja ao seu favor!

0nada
1kit medico 
2smg
3spingarda
4pistola
5escudo
"""

import random 

print("Bem vindo à ilha!")
name = str(input("Qual é o seu nome? "))
hp = int(input(f"Olá, {name}, qual a quantidade de vida que você desejaria? "))
hp_max = hp
shield = int(input("E qual a quantidade de escudo que você desejaria? "))
shield_max = shield

modo = int(input("Escolha a dificuldade de 3 (mais difícil) até 1 (mais fácil)"))
if modo > 3 or modo < 1:
    print("Modo inválido")
    modo = int(input("Escolha a dificuldade de 3 (mais difícil) até 1 (mais fácil)"))

dano_smg = int(23 / modo)
dano_esp = int(70 / modo)
dano_pis = int(25 / modo)
cura_med = int(99 / modo)
cura_shi = int(100 / modo)

num_players = 100
action = 0
slot1 = 0
slot2 = 0
slot3 = 0
item = 0
num_slot = 0

while hp > 0:
    print("O que quer fazer?")
    print("voce tem:")
    if slot1 == 0:
        print("Nada em seu 1o slot")
    elif slot1 == 1:
        print("Um kit médico em seu 1o slot")
    elif slot1 == 2:
        print("Uma SMG em seu 1o slot")
    elif slot1 == 3:
        print("Uma espingarda em seu 1o slot")
    elif slot1 == 4:
        print("Uma pistola em seu 1o slot")
    elif slot1 == 5:
        print("Uma poção de escudo em seu 1o slot")

    if slot2 == 0:
        print("Nada em seu 2o slot")
    elif slot2 == 1:
        print("Um kit médico em seu 2o slot")
    elif slot2 == 2:
        print("Uma SMG em seu 2o slot")
    elif slot2 == 3:
        print("Uma espingarda em seu 2o slot")
    elif slot2 == 4:
        print("Uma pistola em seu 2o slot")
    elif slot2 == 5:
        print("Uma poção de escudo em seu 2o slot")

    if slot3 == 0:
        print("Nada em seu 3o slot")
    elif slot3 == 1:
        print("Um kit médico em seu 3o slot")
    elif slot3 == 2:
        print("Uma SMG em seu 3o slot")
    elif slot3 == 3:
        print("Uma espingarda em seu 3o slot")
    elif slot3 == 4:
        print("Uma pistola em seu 3o slot")
    elif slot3 == 5:
        print("Uma poção de escudo em seu 3o slot")

    action = int(input("1: procurar baú 2: usar item 3: procurar player"))

    while action < 1 or action > 3:
        print("Ação Inválida")
        action = int(input("1: procurar baú 2: usar item 3: procurar player"))

    if action == 1:
        print(f"voce achou:")
        item = random.randint(1, 5)
        if item == 1:
            print("Um kit médico.")
        elif item == 2:
            print("Uma SMG.")
        elif item == 3:
            print("Uma espingarda.")
        elif item == 4:
            print("Uma pistola.")
        elif item == 5:
            print("Uma poção de escudo.")
        num_slot = int(input("Em qual dos seus 3 slots deseja colocar este item? (digite 0 para colocar em nenhum slot) "))

        while num_slot < 0 or num_slot > 3:
            print("Número inválido")
            num_slot = int(input("Em qual dos seus 3 slots deseja colocar este item? (digite 0 para colocar em nenhum slot) "))

        if num_slot == 1:
            slot1 = item
        elif num_slot == 2:
            slot2 = item
        elif num_slot == 3:
            slot3 = item

    elif action == 2:
        print("voce tem:")
        if slot1 == 0:
            print("Nada em seu 1o slot")
        elif slot1 == 1:
            print("Um kit médico em seu 1o slot")
        elif slot1 == 2:
            print("Uma SMG em seu 1o slot")
        elif slot1 == 3:
            print("Uma espingarda em seu 1o slot")
        elif slot1 == 4:
            print("Uma pistola em seu 1o slot")
        elif slot1 == 5:
            print("Uma poção de escudo em seu 1o slot")
    
        if slot2 == 0:
            print("Nada em seu 2o slot")
        elif slot2 == 1:
            print("Um kit médico em seu 2o slot")
        elif slot2 == 2:
            print("Uma SMG em seu 2o slot")
        elif slot2 == 3:
            print("Uma espingarda em seu 2o slot")
        elif slot2 == 4:
            print("Uma pistola em seu 2o slot")
        elif slot2 == 5:
            print("Uma poção de escudo em seu 2o slot")
    
        if slot3 == 0:
            print("Nada em seu 3o slot")
        elif slot3 == 1:
            print("Um kit médico em seu 3o slot")
        elif slot3 == 2:
            print("Uma SMG em seu 3o slot")
        elif slot3 == 3:
            print("Uma espingarda em seu 3o slot")
        elif slot3 == 4:
            print("Uma pistola em seu 3o slot")
        elif slot3 == 5:
            print("Uma poção de escudo em seu 3o slot")

        item = input("Qual dos seus slots deseja usar?")

        if item == 1:
            if slot1 == 1:
                if hp == hp_max:
                    print("Vida no máximo")
                elif hp + cura_med > hp_max:
                    hp = hp_max
                    slot1 = 0
                else:
                    hp += cura_med
                    slot1 = 0
            elif slot1 == 5:
                if shield == shield_max:
                    print("Escudo no máximo")
                elif shield + cura_shi > shield_max:
                    shield = shield_max
                    slot1 = 0
                else:
                    shield += shield_max
                    slot1 = 0
            else:
                print("item inválido")
        elif item == 2:
            if slot2 == 1:
                if hp == hp_max:
                    print("Vida no máximo")
                elif hp + cura_med > hp_max:
                    hp = hp_max
                    slot2 = 0
                else:
                    hp += cura_med
                    slot2 = 0
            elif slot2 == 5:
                if shield == shield_max:
                    print("Escudo no máximo")
                elif shield + cura_shi > shield_max:
                    shield = shield_max
                    slot2 = 0
                else:
                    shield += shield_max
                    slot2 = 0
            else:
                print("item inválido")
        elif item == 3:
            if slot3 == 1:
                if hp == hp_max:
                    print("Vida no máximo")
                elif hp + cura_med > hp_max:
                    hp = hp_max
                    slot3 = 0
                else:
                    hp += cura_med
                    slot3 = 0
            elif slot3 == 5:
                if shield == shield_max:
                    print("Escudo no máximo")
                elif shield + cura_shi > shield_max:
                    shield = shield_max
                    slot3 = 0
                else:
                    shield += shield_max
                    slot3 = 0
            else:
                print("item inválido")
    else:
        player_found = random.randint(0, 1)
        if player_found == 0:
            print("Player não encontrado.")
        else:
            enemy_hp_max = hp_max + (modo - 1) * 25
            enemy_hp = random.randint(1, enemy_hp_max)
            enemy_shield_max = hp_max + (modo - 1) * 25
            enemy_shield = random.randint(1, enemy_shield_max)
            while player_found == 1:
                print("Player encontrado!")
                enemy_item = random.randint(0, 5)
                if enemy_item == 0:
                    print("O inimigo tem nada!")
                elif enemy_item == 1:
                    print("O inimigo tem um kit médico!")
                elif enemy_item == 2:
                    print("O inimigo tem uma SMG!")
                elif enemy_item == 3:
                    print("O inimigo tem uma espingarda!")
                elif enemy_item == 4:
                    print("O inimigo tem uma pistola!")
                elif enemy_item == 5:
                    print("O inimigo tem uma poção de escudo!")
                luta = input("Deseja lutar com o inimigo? ").lower()
                while luta != "sim" and luta != "nao" and luta != "não":
                    print("Resposta inválida")
                    luta = input("Deseja lutar com o inimigo? ").lower()
                if luta != "sim":
                    fuga = random.randint(1, 3)
                    if fuga > 1:
                        print("escapou da luta")
                        player_found = 0
                    else:
                        if enemy_item == 2:
                            if shield > dano_smg * modo:
                                shield -= dano_smg * modo
                            else:
                                dano_resto = dano_smg * modo - shield
                                shield = 0
                                hp -= dano_resto
                            print(f"O inimigo atirou em você, você tem {shield} de escudo e {hp} de vida")
                        elif enemy_item == 3:
                            if shield > dano_esp * modo:
                                shield -= dano_esp * modo
                            else:
                                dano_resto = dano_esp * modo - shield
                                shield = 0
                                hp -= dano_resto
                            print(f"O inimigo atirou em você, você tem {shield} de escudo e {hp} de vida")
                        elif enemy_item == 4:
                            if shield > dano_pis * modo:
                                shield -= dano_pis * modo
                            else:
                                dano_resto = dano_pis * modo - shield
                                shield = 0
                                hp -= dano_resto
                            print(f"O inimigo atirou em você, você tem {shield} de escudo e {hp} de vida")
                else:
                    print("fotnite")