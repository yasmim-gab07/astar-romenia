
# -*- coding: utf-8 -*-
# Fase 5 - O laco principal da busca A*

from mapa import mapa_romenia, heuristica_bucareste


# PASSO 1 - Funcao principal do algoritmo A*
def busca_a_estrela(inicio, objetivo):
    """Encontra o melhor caminho usando o algoritmo A*."""

    fronteira = [
        (heuristica_bucareste[inicio], 0, inicio, [inicio])
    ]

    explorados = set()

    # Repete enquanto existirem nos na fronteira
    while fronteira:

        # Escolhe o no com menor valor de f
        fronteira.sort(key=lambda no: no[0])

        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)

        # Testa o objetivo quando o no sai da fronteira
        if cidade_atual == objetivo:
            return caminho, g_atual

        # Ignora cidades que ja foram exploradas
        if cidade_atual in explorados:
            continue

        explorados.add(cidade_atual)

        # Gera os vizinhos da cidade atual
        for vizinho, custo_estrada in mapa_romenia[cidade_atual].items():

            if vizinho not in explorados:
                novo_g = g_atual + custo_estrada
                novo_f = novo_g + heuristica_bucareste[vizinho]

                fronteira.append((
                    novo_f,
                    novo_g,
                    vizinho,
                    caminho + [vizinho]
                ))

    return None, float('inf')


# PASSO 2 - Executar a busca principal
print("BUSCA A*")
caminho, custo = busca_a_estrela('Arad', 'Bucharest')

print("Caminho:", " -> ".join(caminho))
print("Custo:", custo, "km")
print("Passos:", len(caminho) - 1, "estradas")


# DESAFIO 1 - Busca gulosa, ordenando somente por h
def busca_gulosa(inicio, objetivo):
    fronteira = [
        (heuristica_bucareste[inicio], 0, inicio, [inicio])
    ]

    explorados = set()

    while fronteira:
        fronteira.sort(
            key=lambda no: heuristica_bucareste[no[2]]
        )

        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)

        if cidade_atual == objetivo:
            return caminho, g_atual

        if cidade_atual in explorados:
            continue

        explorados.add(cidade_atual)

        for vizinho, custo_estrada in mapa_romenia[cidade_atual].items():
            if vizinho not in explorados:
                novo_g = g_atual + custo_estrada
                novo_f = novo_g + heuristica_bucareste[vizinho]

                fronteira.append((
                    novo_f, novo_g, vizinho, caminho + [vizinho]
                ))

    return None, float('inf')


print()
print("DESAFIO 1 - BUSCA GULOSA")
caminho_guloso, custo_guloso = busca_gulosa('Arad', 'Bucharest')
print("Caminho:", " -> ".join(caminho_guloso))
print("Custo:", custo_guloso, "km")


# DESAFIO 2 - Testar o objetivo ao gerar o vizinho
def busca_objetivo_ao_gerar(inicio, objetivo):
    fronteira = [
        (heuristica_bucareste[inicio], 0, inicio, [inicio])
    ]

    explorados = set()

    while fronteira:
        fronteira.sort(key=lambda no: no[0])

        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)

        if cidade_atual in explorados:
            continue

        explorados.add(cidade_atual)

        for vizinho, custo_estrada in mapa_romenia[cidade_atual].items():
            if vizinho not in explorados:
                novo_g = g_atual + custo_estrada

                # Teste antecipado: retorna assim que gera o objetivo
                if vizinho == objetivo:
                    return caminho + [vizinho], novo_g

                novo_f = novo_g + heuristica_bucareste[vizinho]

                fronteira.append((
                    novo_f, novo_g, vizinho, caminho + [vizinho]
                ))

    return None, float('inf')


print()
print("DESAFIO 2 - OBJETIVO TESTADO AO GERAR")
caminho_antecipado, custo_antecipado = busca_objetivo_ao_gerar(
    'Arad', 'Bucharest'
)
print("Caminho:", " -> ".join(caminho_antecipado))
print("Custo:", custo_antecipado, "km")
