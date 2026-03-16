import matplotlib.pyplot as plt #importa a biblioteca matplotlib para o grafico
import numpy as np #importa a biblioteca numpy para as cores do grafico

class livro: #cria o objeto livro e define seus complementos
    def __init__(self, titulo, autor, genero, quantidade):
        self.titulo = titulo
        self.autor = autor
        self.genero = genero
        self.quantidade = quantidade

biblioteca = [] #cria a lista de livros

#DEFINE AS FUNÇÕES DO PROGRAMA
def cadastrar_livro(): #pede para o usuario as informações do livro para cadastrar
    titulo = input("Digite o título do livro: ")
    autor = input("Digite o autor do livro: ")
    genero = input("Digite o gênero do livro: ")
    quantidade = int(input("Digite a quantidade de livros disponíveis: "))

    novo_livro = livro(titulo, autor, genero, quantidade)
    biblioteca.append(novo_livro)  #adiciona o livro na lista
    print(f"\nO livro '{titulo}' foi cadastrado!")

def listar_livros():    #função para listar os livros ja cadastrados
    print("\n---Lista de livros da biblioteca---")
    if not biblioteca:     #caso nenhum livro estja cadastrado
        print("\n Nennhum livro cadastrado!")
        return
    
    for livro in biblioteca:  #mostra todos os livros da lista com nome do autor e a quantidade
        print(f'\n {livro.titulo} por "{livro.autor}". Disponíveis: {livro.quantidade} ')

def buscar_livro_por_titulo():    #função de buscar os livros
    if not biblioteca:    #caso não tenha livros cadastrados
        print("\n Nennhum livro cadastrado!")
        return

    titulo_busca = input("\n Digite o título do livro que deseja buscar: ")   #pede para escrever o livro que deseja busvar
    livro_encontrado = None    #cria uma variavel nula
    for livro in biblioteca:   #passa por todos livros da lista
        if livro.titulo.lower() == titulo_busca.lower():    #deixa tudo minusculo pra ficar igual
            livro_encontrado = livro  #se a entrada do usuario for igual a um livro da lista
            break

    if livro_encontrado:   #mostra  o livro encontrado
        print("\n--- Livro Encontrado ---")
        print(f"Título: {livro_encontrado.titulo}")
        print(f"Autor: {livro_encontrado.autor}")
        print(f"Gênero: {livro_encontrado.genero}")
        print(f"Quantidade: {livro_encontrado.quantidade}")
        print("------------------------")
    else:    #caso não temha encontrado um livro
        print(f"\n O livro com o título '{titulo_busca}' não foi encontrado.")

def gerar_grafico():     #função para gerar grafico dos generos
    if not biblioteca:   #caso não tenha livros cadastrados
        print("\n Nennhum livro cadastrado!")
        return
    generos = {}   #cria um dicionario vazio para criar uma variavel com os generos e a quantidade
    for livro in biblioteca:
        if livro.genero in generos:   #condição para somar a quantidade de livros do genero
            generos[livro.genero] += livro.quantidade    #soma com a quntidade que ja tinha
        else:
            generos[livro.genero] = livro.quantidade#caso o genero ainda não exista no dicionario ele adiciona

    nomes_generos = list(generos.keys())     #tranforma as chaves do dicionario em lista
    quantidades = list(generos.values())     #tranforma os valores do dicionario em lista

    mapa_de_cores = plt.cm.get_cmap('tab10', len(nomes_generos))    #selecionando o mapa de cores que vai ficar na barra

    cores_automaticas = mapa_de_cores(np.linspace(0, 1, len(nomes_generos)))   #gera a lista de cores

    plt.figure(figsize=(10, 6))   #configura o tamanho da janela do grafico
    plt.bar(nomes_generos, quantidades, color = cores_automaticas)   #configura para ser os grafico em barras, as variaveis e as cores 
    plt.xlabel('Gênero')   #nome do eixo X
    plt.ylabel('Quantidade de Livros')   #nome do eixo Y
    plt.title('Quantidade de Livros por Gênero')   #titulo do grafico
    plt.xticks(rotation=45, ha='right')   #rotaciona os nomes do generos
    plt.tight_layout()   #ajusta do grafico
    plt.show()   #aparece o grafico na tela


#MENU PRINCIPAL DO PROGRAMA
while True:  #laço do menu
        #opções das funções 
        print("\n--- Sistema de Gerenciamento de Biblioteca ---")
        print("1. Cadastrar Novo Livro")
        print("2. Listar Todos os Livros")
        print("3. Buscar Livro por Título")
        print("4. Gerar Gráfico de Livros por Gênero")
        print("5. Sair")

        #usuario escolhe
        opcao = input("Escolha uma opção: ")

        #condições que seleciona as funções
        if opcao == '1':
            cadastrar_livro()
        elif opcao == '2':
            listar_livros()
        elif opcao == '3':
            buscar_livro_por_titulo()
        elif opcao == '4':
            gerar_grafico()
        elif opcao == '5':
            print("Saindo do sistema. Até logo!")
            break  #pra encerrar o loop e o programa
        else:
            print("Opção inválida. Por favor, tente novamente.")  #caso usuario não selecione uma opção existente
    