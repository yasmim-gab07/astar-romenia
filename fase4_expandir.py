
# -*- coding: utf-8 -*-
# fase4_expandir.py
# Fase 4: transformar a expansão em função e repetir a busca.

# PASSO 1: importar os dados do mapa
from mapa import mapa_romenia, heuristica_bucareste


# PASSO 2: mostrar a fronteira de forma resumida
def mostrar_fronteira(fronteira):
    """Mostra as cidades da fronteira e seus valores de f."""
    partes = []

    for f, g, cidade, caminho in fronteira:
        partes.append(f'{cidade}(f={f})')

    print('   fronteira:', ', '.join(partes))


# PASSO 3: função que expande um nó
def expandir(no, explorados):
    """Gera os filhos do nó, ignorando cidades já exploradas."""

    f_atual, g_atual, cidade_atual, caminho = no
    filhos = []

    # Percorre os vizinhos da cidade atual
    for vizinho, custo_estrada in mapa_romenia[cidade_atual].items():

        # Se a cidade já foi explorada, pula para o próximo vizinho
        if vizinho in explorados:
            continue

        # Calcula os novos valores de g e f
        novo_g = g_atual + custo_estrada
        novo_f = novo_g + heuristica_bucareste[vizinho]

        # Cria o novo nó e adiciona à lista de filhos
        filhos.append((novo_f, novo_g, vizinho, caminho + [vizinho]))

    return filhos


# PASSO 4: preparar a fronteira e os explorados
inicio = 'Arad'

# Cada nó possui: (f, g, cidade, caminho)
fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]

# Set guarda as cidades que já foram expandidas
explorados = set()


# PASSO 5: repetir as rodadas
# DESAFIO: usar range(1, 7) para executar seis rodadas
for rodada in range(1, 7):

    # Organiza a fronteira pelo menor valor de f
    fronteira.sort(key=lambda no: no[0])

    # Retira o nó de menor f
    no = fronteira.pop(0)
    cidade = no[2]

    # Marca a cidade como explorada
    explorados.add(cidade)

    print(f'Rodada {rodada}: expandindo {cidade} (f={no[0]}, g={no[1]})')

    # Adiciona os filhos encontrados à fronteira
    fronteira = fronteira + expandir(no, explorados)

    # Mostra a situação atual da busca
    mostrar_fronteira(fronteira)
    print('   explorados:', sorted(explorados))
    print()
