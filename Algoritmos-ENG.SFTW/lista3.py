# 1. Básico: Retorna o índice da primeira ocorrência ou -1 

def busca_sequencial(lista, alvo):
    for i in range(len(lista)):
        if lista[i] == alvo:
            return i
    return -1

# 2. Contagem de ocorrências: Quantas vezes o alvo aparece 

def contar_ocorrencias(lista, alvo):
    contador = 0
    for item in lista:
        if item == alvo:
            contador += 1
    return contador

# 3. Menor índice: Encontra o índice do menor valor sem usar min() 

def indice_menor_valor(lista):
    if not lista: return -1
    menor_idx = 0
    for i in range(1, len(lista)):
        if lista[i] < lista[menor_idx]:
            menor_idx = i
    return menor_idx

# 4. Busca em lista de strings: Retorna o índice (case-insensitive) 

def busca_string_case_isento(lista, alvo):
    alvo_lower = alvo.lower()
    for i, nome in enumerate(lista):
        if nome.lower() == alvo_lower:
            return i
    return -1

# 5. Busca com condição: Primeiro aluno com idade >= 18 

def buscar_aluno_maior(alunos):
    for aluno in alunos:
        if aluno.get("idade", 0) >= 18:
            return aluno.get("nome")
    return "Nenhum aluno encontrado"

# 6. Busca em matriz (2D): Retorna posição (linha, coluna) ou (-1, -1) 

def busca_sequencial_matriz(matriz, alvo):
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            if matriz[i][j] == alvo:
                return (i, j)
    return (-1, -1)

# 7. Busca com limite: Primeiro número > 50. Retorna índice e valor
def busca_maior_que_50(lista):
    for i, valor in enumerate(lista):
        if valor > 50:
            return i, valor
    return -1, None

# 8. Busca em lista ordenada (Sequencial pura para testes) 

def busca_sequencial_em_ordenada(lista, alvo):
  
    for i in range(len(lista)):
        if lista[i] == alvo:
            return i
        elif lista[i] > alvo:
            break
    return -1

# 9. Desafio: Aluno com nota > 7 e nome começando com "A" 

def busca_alunos_variados(alunos_notas):
    for nome, nota in alunos_notas:
        if nota > 7 and nome.upper().startswith("A"):
            return nome
    return "Não encontrado"




# 1. Básico: Busca binária tradicional 

def busca_binaria(lista, alvo):
    inicio, fim = 0, len(lista) - 1
    while inicio <= fim:
        meio = (inicio + fim) // 2
        if lista[meio] == alvo:
            return meio
        elif lista[meio] < alvo:
            inicio = meio + 1
        else:
            fim = meio - 1
    return -1

# 2. Menor índice: Primeira ocorrência em lista com duplicatas 

def busca_binaria_primeira_ocorrencia(lista, alvo):
    inicio, fim = 0, len(lista) - 1
    resultado = -1
    while inicio <= fim:
        meio = (inicio + fim) // 2
        if lista[meio] == alvo:
            resultado = meio
            fim = meio - 1 
        elif lista[meio] < alvo:
            inicio = meio + 1
        else:
            fim = meio - 1
    return resultado

# 3. Maior índice: Última ocorrência em lista com duplicatas 

def busca_binaria_ultima_ocorrencia(lista, alvo):
    inicio, fim = 0, len(lista) - 1
    resultado = -1
    while inicio <= fim:
        meio = (inicio + fim) // 2
        if lista[meio] == alvo:
            resultado = meio
            inicio = meio + 1 
        elif lista[meio] < alvo:
            inicio = meio + 1
        else:
            fim = meio - 1
    return resultado

# 4. Busca de inserção: Índice onde manteria a ordem 

def busca_insercao(lista, alvo):

    inicio, fim = 0, len(lista) - 1
    while inicio <= fim:
        meio = (inicio + fim) // 2
        if lista[meio] == alvo:
            return meio
        elif lista[meio] < alvo:
            inicio = meio + 1
        else:
            fim = meio - 1
    return inicio 

# 5. Busca em lista de strings ordenada (case-insensitive) 

def busca_binaria_strings(lista, alvo):
    inicio, fim = 0, len(lista) - 1
    alvo_lower = alvo.lower()
    while inicio <= fim:
        meio = (inicio + fim) // 2
        item_lower = lista[meio].lower()
        if item_lower == alvo_lower:
            return meio
        elif item_lower < alvo_lower:
            inicio = meio + 1
        else:
            fim = meio - 1
    return -1

# 6. Encontrar o valor mais próximo 

def busca_mais_proximo(lista, alvo):
    if not lista: return -1
    pos_insercao = busca_insercao(lista, alvo)
    
    if pos_insercao == 0: return 0
    if pos_insercao == len(lista): return len(lista) - 1
    
    
    esq = lista[pos_insercao - 1]
    dir = lista[pos_insercao]
    if abs(alvo - esq) <= abs(alvo - dir):
        return pos_insercao - 1
    return pos_insercao

# 7. Contar elementos menores que X 

def contar_menores(lista, alvo):
    primeira = busca_binaria_primeira_ocorrencia(lista, alvo)
    return primeira if primeira != -1 else busca_insercao(lista, alvo)

# 8. Busca em matriz ordenada: Otimizada O(m+n) 

def busca_matriz_ordenada(matriz, alvo):
    if not matriz or not matriz[0]: return (-1, -1)
    linhas, colunas = len(matriz), len(matriz[0])
    l, c = 0, colunas - 1

    while l < linhas and c >= 0:
        if matriz[l][c] == alvo:
            return (l, c)
        elif matriz[l][c] > alvo:
            c -= 1 
        else:
            l += 1 
    return (-1, -1)

# 9. Desafio - Rotated Sorted Array 
def busca_rotacionada(lista, alvo):
    inicio, fim = 0, len(lista) - 1
    while inicio <= fim:
        meio = (inicio + fim) // 2
        if lista[meio] == alvo:
            return meio
        
   
        if lista[inicio] <= lista[meio]:
            if lista[inicio] <= alvo < lista[meio]:
                fim = meio - 1 
            else:
                inicio = meio + 1 
       
        else:
            if lista[meio] < alvo <= lista[fim]:
                inicio = meio + 1 
            else:
                fim = meio - 1 
    return -1


if __name__ == "__main__":
    numeros = [3, 7, 12, 18, 25, 31, 47, 53]
    duplicatas = [1, 2, 2, 2, 3, 4]
    nomes = ["Ana", "Bruno", "Carla", "Daniel"]

    print("busca_sequencial:", busca_sequencial([10, 20, 30], 20))
    print("contar_ocorrencias:", contar_ocorrencias([2, 3, 2, 2, 5], 2))
    print("indice_menor_valor:", indice_menor_valor([9, 4, 6, 1, 7]))
    print("busca_string_case_isento:", busca_string_case_isento(nomes, "cArLa"))
    print("busca_binaria:", busca_binaria(numeros, 25))
    print(
        "busca_binaria_primeira_ocorrencia:",
        busca_binaria_primeira_ocorrencia(duplicatas, 2),
    )
    print(
        "busca_binaria_ultima_ocorrencia:",
        busca_binaria_ultima_ocorrencia(duplicatas, 2),
    )
    print("busca_insercao:", busca_insercao(numeros, 26))