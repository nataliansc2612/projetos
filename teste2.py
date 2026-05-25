# Lê a linha de entrada e separa os produtos em uma lista
produtos = input().strip().split()

# TODO: Crie uma estrutura para contar quantas vezes cada produto aparece na lista

# Dica: Use um laço para percorrer a lista e atualizar a contagem de cada produto
produtos_unicos = []
for produto in produtos:
    if produto not in produtos_unicos:
        produtos_unicos.append(produto)

# Inicialize variáveis para armazenar o produto mais frequente e sua contagem
mais_frequente = None
maior_contagem = -1

# Percorra a lista original para garantir o critério de desempate (primeira ocorrência)
for produto in produtos_unicos:
    frequencia = produtos.count(produto)
    if frequencia > maior_contagem:
        maior_contagem = frequencia
        mais_frequente = produto
    # TODO: Obtenha a contagem do produto atual e atualize mais_frequente se necessário
    pass  # Substitua pelo código que compara e atualiza o produto mais frequente

# Imprima o produto mais frequente
print(mais_frequente)