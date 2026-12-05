import random

placar_jogador = 0
placar_maquina = 0

cartas = ['A','2','3','4','5','6','7','8','9','10','J','Q','K']
naipes = ['copas','ouros','paus','espada']

def criar_baralho():
    baralho = []

    for naipe in naipes:
        for carta in cartas:
            baralho.append((carta,naipe))
   
    random.shuffle(baralho)
    return baralho

def somar_pontos(mao):
    pontos = 0
    ases = 0

    for carta, naipe in(mao):
        if carta == 'J' or carta == 'Q' or carta == 'K':
            pontos += 10
        
        elif carta == 'A':
            pontos += 11
            ases += 1
        
        else:
            pontos = pontos + int(carta)
    
    while pontos > 21 and ases > 0:
        pontos = pontos - 10
        ases = ases - 1

    return pontos

while placar_jogador < 5 and placar_maquina < 5:
    print('NOVA RODADA')

    baralho = criar_baralho()

    jogador = []
    maquina = []

    for i in range(2):
        jogador.append(baralho.pop())
        maquina.append(baralho.pop())

    pontos_jogador = somar_pontos(jogador)
    pontos_maquina = somar_pontos(maquina)

    print("Suas cartas:", jogador)
    print("Seus pontos:", pontos_jogador)

    while pontos_jogador < 21:

        resposta = input("Quer outra carta? (s/n): ")

        if resposta == "s":
            jogador.append(baralho.pop())
            pontos_jogador = somar_pontos(jogador)

            print("Suas cartas:", jogador)
            print("Seus pontos:", pontos_jogador)

        elif resposta == "n":
            break

        else:
            print("Resposta inválida.")

    if pontos_jogador > 21:
        print("Jogador perdeu a rodada!")
        placar_maquina += 1

    else:

        print('vez da maquina')

        while pontos_maquina < 17:
            maquina.append(baralho.pop())
            pontos_maquina = somar_pontos(maquina)

        print("Cartas da máquina:", maquina)
        print("Pontos da máquina:", pontos_maquina)

        if pontos_maquina > 21:
            print('máquina perdeu a rodada')
            placar_jogador += 1

        elif pontos_jogador > pontos_maquina:
            print('jogador ganhou a rodada')
            placar_jogador += 1

        elif pontos_maquina > pontos_jogador:
            print('máquina ganhou a rodada')
            placar_maquina += 1

        else:
            print('empate! Ninguém ganha ponto')

    print("PLACAR")
    print("Jogador:", placar_jogador)
    print("Máquina:", placar_maquina)

if placar_jogador == 5:
    print("Jogador venceu o jogo!")

else:
    print("Máquina venceu o jogo!")