# ===== Imports =====
import random  # Gera o número secreto aleatório
import json    # Lê/Escreve o arquivo ranking.json
import os      # Verifica existência de arquivo e limpa a tela


# ===== Função: exibir as regras =====
def regras():
    print("=== JOGO DE ADIVINHAÇÃO ===") # Título do jogo
    print("Você terá que adivinhar um número de 1 a 20") # Faixa do número secreto
    print("Você tem no máximo 10 tentativas") # Limite de tentativas
    print("A partir da 5ª tentativa, você receberá dicas!") # Quando começam as dicas
    print("--------------------------------------------") # Linha separadora


# ===== Função: carregar o ranking do arquivo =====
def carregar_ranking():
    if os.path.exists("ranking.json"): # Só tenta ler se o arquivo existir
        try:
            with open("ranking.json", "r") as arquivo: # Abre o JSON em modo leitura
                return json.load(arquivo) # Converte JSON → lista de dicionários
        except:  # Se der erro (arquivo corrompido, etc.)
            return [] # Retorna lista vazia para não quebrar o jogo
    return [] # Se o arquivo não existe, retorna lista vazia porque ainda não há ranking salvo



# ===== Função: salvar o ranking no arquivo =====
def salvar_ranking(ranking):
    with open("ranking.json", "w") as arquivo: # Abre/Cria o JSON em modo escrita
        json.dump(ranking, arquivo) # Salva a lista (ranking) no arquivo


# ===== Função: exibir o ranking =====
def exibir_ranking(ranking):
    print("\n=== RANKING DOS MELHORES JOGADORES ===") # Título da seção do ranking
    if not ranking: # Se a lista estiver vazia...
        print("Ainda não há jogadores no ranking!") # Avisa que não há dados
        return # E encerra a função aqui

    # Ordena pelo número de tentativas (menor = melhor)
    ranking_ordenado = sorted(ranking, key=lambda x: x['tentativas'])  # Usa a chave 'tentativas' como critério

    # Mostra apenas os 5 melhores (se quiser todos, troque por: "for i, jogador in enumerate(ranking_ordenado, 1):")
    for i, jogador in enumerate(ranking_ordenado[:5], 1):  # enumerate numera começando em 1
        print(f"{i}º - {jogador['nome']}: {jogador['tentativas']} tentativas")  # Linha formatada do ranking


# ===== Função: dar dicas a partir de certas tentativas =====
def dar_dica(tentativa, numero_secreto, palpite):
    if tentativa >= 5: # A partir da 5ª tentativa, dá dica de maior/menor
        if palpite < numero_secreto:
            print("Dica: O número é MAIOR que o seu palpite")
        else:
            print("Dica: O número é MENOR que o seu palpite")

    if tentativa >= 7: # A partir da 7ª tentativa, diz se é par/ímpar
        if numero_secreto % 2 == 0:
            print("Dica: O número é PAR")
        else:
            print("Dica: O número é ÍMPAR")

    if tentativa >= 9: # A partir da 9ª, dica de proximidade
        diferenca = abs(numero_secreto - palpite) # Distância entre palpite e o secreto
        if diferenca > 18:
            print("Dica: Você está MUITO LONGE do número")
        elif diferenca > 10:
            print("Dica: Você está LONGE do número")
        elif diferenca > 5:
            print("Dica: Você está PERTO do número")
        else:
            print("Dica: Você está MUITO PERTO do número")


# ===== Função: loop de jogo (uma partida) =====
def jogo_adivinhacao():
    numero_secreto = random.randint(1, 20)                 # Sorteia o número secreto entre 1 e 20
    tentativas = 0                                         # Zera contador de tentativas
    palpites = []                                          # Guarda todos os palpites dados
    print(f"\nNúmero secreto gerado! Boa sorte!")          # Mensagem inicial da partida

    while tentativas < 10:                                 # Permite no máximo 10 tentativas
        try:
            palpite = int(input('\nInforme um número entre 1 e 20: '))  # Lê palpite como inteiro

            # Validação de faixa (ATENÇÃO: seu código estava permitindo até 50; o correto é 20)
            if palpite < 1 or palpite > 20:                # Garante palpite entre 1 e 20
                print("Por favor, digite um número entre 1 e 20.")
                continue                                   # Volta ao início do laço sem contar tentativa
            elif palpite in palpites:                  # Se já foi palpitado antes...
                print("Você já tentou esse número. Tente outro.")
                continue
            else:                             # Volta ao início do laço sem contar tentativa
                tentativas += 1                                # Conta a tentativa válida
                palpites.append(palpite)                       # Armazena o palpite feito

                if palpite == numero_secreto:                  # Se acertou...
                    print(f'\nPARABÉNS! Você acertou o número secreto em {tentativas} tentativas!')
                    print(f'Seus palpites: {palpites}')        # Mostra o histórico de palpites

                # Após vitória, pergunta nome e salva no ranking
                    nome = input("Digite seu nome para o ranking: ")
                    ranking = carregar_ranking()               # Lê o ranking atual do arquivo
                    ranking.append({"nome": nome, "tentativas": tentativas})  # Adiciona este resultado
                    salvar_ranking(ranking)                    # Persiste no arquivo
                    return                                     # Encerra a partida (vitória)

                else:                                          # Se não acertou...
                    print('Tente novamente')                   # Incentivo
                    dar_dica(tentativas, numero_secreto, palpite)  # Fornece dica conforme as regras

        except ValueError:                                  # Se o input não for número inteiro
            print("Por favor, digite um número válido.")

    # Se sair do while por exceder tentativas, perdeu
    print(f'\nVocê perdeu! O número secreto era {numero_secreto}')
    print(f'Seus palpites: {palpites}')                    # Mostra o histórico mesmo na derrota


# ===== Função: menu principal (aplicação) =====
def main():
    while True:                                            # Loop do menu até o usuário sair
        regras()                                           # Mostra regras a cada volta do menu
        ranking = carregar_ranking()                       # Carrega ranking para exibir
        exibir_ranking(ranking)                            # Mostra o ranking no menu

        print("\n1 - Jogar")                               # Opção de iniciar partida
        print("2 - Sair")                                  # Opção de encerrar o programa
        opcao = input("\nEscolha uma opção: ")             # Lê a escolha

        if opcao == "1":                                   # Se escolher jogar...
            jogo_adivinhacao()                             # Executa uma partida
        elif opcao == "2":                                 # Se escolher sair...
            print("Obrigado por jogar! Até a próxima!")    # Mensagem de despedida
            break                                          # Sai do loop principal
        else:                                              # Qualquer outra entrada é inválida
            print("Opção inválida! Tente novamente.")

        input("\nPressione Enter para continuar...")       # Pausa para leitura
        os.system('cls' if os.name == 'nt' else 'clear')   # Limpa a tela (Windows: cls / Linux/Mac: clear)


# ===== Ponto de entrada do programa =====
main()                                                     # Inicia o programa chamando o menu principal
