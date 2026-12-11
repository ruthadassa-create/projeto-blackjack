import random
import time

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

def mostrar_cartas(mao):
    for carta, naipe in mao:
        print(f'{carta} de {naipe}')

def distribuir_cartas(baralho):
    jogador = []
    maquina = []

    for i in range(2):
        jogador.append(baralho.pop())
        maquina.append(baralho.pop())

    return jogador, maquina

def vez_jogador(jogador, baralho):
    pontos_jogador = somar_pontos(jogador)

    print('\nSuas cartas:')
    mostrar_cartas(jogador)
    print('Seus pontos:', pontos_jogador)

    while pontos_jogador < 21:
        
        resposta = input('Quer outra carta? (s/n): ').strip().lower()
        if resposta == 's':
            print('Comprando carta...')
            time.sleep(1)

            jogador.append(baralho.pop())
            pontos_jogador = somar_pontos(jogador)

            print('Suas cartas:')
            mostrar_cartas(jogador)
            print('Seus pontos:', pontos_jogador)

        elif resposta == 'n':
            break
        
        else:
            print('Resposta inválida')

    return pontos_jogador

def vez_maquina(maquina, baralho):
    print('\nVEZ DA MÁQUINA')
    time.sleep(2)

    pontos_maquina = somar_pontos(maquina)

    print('Cartas da máquina:')
    mostrar_cartas(maquina)
    print('Pontos da máquina:', pontos_maquina)

    while pontos_maquina < 17:
        print('Máquina pensando...')
        time.sleep(2)

        print('A máquina decidiu comprar outra carta')
        time.sleep(1)

        maquina.append(baralho.pop())
        pontos_maquina = somar_pontos(maquina)

        print('Cartas da máquina:')
        mostrar_cartas(maquina)
        print('Pontos da máquina:', pontos_maquina)
        
    if pontos_maquina <= 21:
        time.sleep(1)
        print('A máquina decidiu parar')

    return pontos_maquina

def decidir_vencedor(pontos_jogador, pontos_maquina):

    print('\nCalculando o resultado...')
    time.sleep(3)

    print('\nRESULTADO DA RODADA')

    if pontos_jogador > 21:
        print('Jogador perdeu a rodada!')
        return 'maquina'

    elif pontos_maquina > 21:
        print('Máquina perdeu a rodada!')
        return 'jogador'

    elif pontos_jogador > pontos_maquina:
        print('Jogador ganhou a rodada!')
        return 'jogador'

    elif pontos_maquina > pontos_jogador:
        print('Máquina ganhou a rodada!')
        return 'maquina'

    else:
        print('Empate! Ninguém ganha ponto')
        return 'empate'
       
def salvar_resultado(nome, placar_jogador, placar_maquina):

    with open('historico.txt', 'a', encoding='utf-8') as arquivo:

        arquivo.write(f'Jogador: {nome}\n')
        arquivo.write(f'Placar do jogador: {placar_jogador}\n')
        arquivo.write(f'Placar da máquina: {placar_maquina}\n')

        if placar_jogador == 5:
            arquivo.write(f'Vencedor: {nome}\n')

        else:
            arquivo.write('Vencedor: Máquina\n')

        arquivo.write('-' * 30 + '\n')

print('BLACKJACK - JOGO 21')

nome = input('Digite seu nome: ').strip()

print(f'Bem-vindo(a), {nome}!')

while placar_jogador < 5 and placar_maquina < 5:

    print('\nNOVA RODADA')
    time.sleep(2)

    baralho = criar_baralho()
    jogador, maquina = distribuir_cartas(baralho)
   
    print('Primeira carta da máquina:')
    mostrar_cartas(maquina[:1])

    pontos_jogador = vez_jogador(jogador, baralho)

    if pontos_jogador <= 21:
        pontos_maquina = vez_maquina(maquina, baralho)

    else:
        pontos_maquina = somar_pontos(maquina)
        
    vencedor = decidir_vencedor(pontos_jogador, pontos_maquina)
    
    if vencedor == 'jogador':
        placar_jogador += 1

    elif vencedor == 'maquina':
        placar_maquina += 1

    time.sleep(2)

    print('\nPLACAR')
    print(f'{nome}:', placar_jogador)
    print('Máquina:', placar_maquina)

    time.sleep(3)
   
if placar_jogador == 5:
    print(f'\n{nome} venceu o jogo!')

else:
    print('\nMáquina venceu o jogo!')

salvar_resultado(nome, placar_jogador, placar_maquina)

print('Resultado salvo no histórico!')
