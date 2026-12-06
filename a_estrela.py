
# -*- coding: utf-8 -*-
# a_estrela.py — Fase 6: programa completo da busca A*
#
# f(n) = g(n) + h(n)
# g(n): custo real desde a origem
# h(n): estimativa até Bucareste
# f(n): custo estimado do caminho passando pelo nó

from mapa import mapa_romenia, heuristica_bucareste


# ----- PASSO 1: resumo da fronteira -----

def resumo_fronteira(fronteira):
    return ', '.join(
        f'{cidade}({f})'
        for f, g, cidade, caminho in fronteira
    )


# ----- PASSO 2: busca A* -----

def busca_a_estrela(inicio, objetivo, grafo, heuristica, mostrar=True):

    fronteira = [(heuristica.get(inicio, 0), 0, inicio, [inicio])]
    explorados = set()
    iteracao = 0

    if mostrar:
        print(f'--- Busca A* de {inicio} para {objetivo} ---')

    while fronteira:
        iteracao += 1

        fronteira.sort(key=lambda no: no[0])
        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)

        if mostrar:
            print(
                f'{iteracao}. Expandindo: {cidade_atual} | '
                f'g(n)={g_atual}, h(n)={heuristica.get(cidade_atual, 0)} '
                f'-> f(n)={f_atual}'
            )

        if cidade_atual == objetivo:
            return caminho, g_atual, iteracao

        if cidade_atual in explorados:
            continue

        explorados.add(cidade_atual)

        # Percorre os vizinhos e seus custos
        for vizinho, custo_estrada in grafo.get(cidade_atual, {}).items():

            if vizinho not in explorados:
                novo_g = g_atual + custo_estrada
                novo_f = novo_g + heuristica.get(vizinho, 0)

                fronteira.append(
                    (novo_f, novo_g, vizinho, caminho + [vizinho])
                )

        if mostrar:
            fronteira.sort(key=lambda no: no[0])
            print('   fronteira:', resumo_fronteira(fronteira))

    return None, float('inf'), iteracao


# ----- PASSO 3: programa principal -----

def main():

    caminho, custo, iteracoes = busca_a_estrela(
        'Arad',
        'Bucharest',
        mapa_romenia,
        heuristica_bucareste
    )

    print()
    print('--- Resultado ---')

    if caminho:
        print('Caminho encontrado:', ' -> '.join(caminho))
        print(f'Custo real total: {custo} km em {len(caminho) - 1} passos')
        print(f'Iterações realizadas: {iteracoes}')
    else:
        print('Não foi possível encontrar um caminho.')

    # Conferência automática do resultado
    if caminho and custo == 418 and len(caminho) - 1 == 4:
        print('Conferido: igual ao livro (418 km, 4 passos).')
    else:
        print('ATENÇÃO: o livro espera 418 km em 4 passos.')

    # Outras cidades de origem
    print()
    print('--- Outras origens (sem rastro) ---')

    for origem in ['Timisoara', 'Oradea', 'Craiova', 'Iasi']:
        caminho, custo, iteracoes = busca_a_estrela(
            origem,
            'Bucharest',
            mapa_romenia,
            heuristica_bucareste,
            mostrar=False
        )

        if caminho:
            print(f'{origem:<10} {custo:>4} km ', ' -> '.join(caminho))

    # ----- DESAFIO 1: heurística zero -----

    print()
    print('--- DESAFIO 1: busca com heurística zero ---')

    h_zero = {cidade: 0 for cidade in mapa_romenia}

    caminho_zero, custo_zero, iteracoes_zero = busca_a_estrela(
        'Arad',
        'Bucharest',
        mapa_romenia,
        h_zero,
        mostrar=False
    )

    print('Custo:', custo_zero, 'km')
    print('Iterações:', iteracoes_zero)

    # ----- DESAFIO 2: outras cidades de origem -----

    print()
    print('--- DESAFIO 2: outras cidades de origem ---')

    for origem in ['Lugoj', 'Mehadia', 'Eforie']:
        caminho, custo, iteracoes = busca_a_estrela(
            origem,
            'Bucharest',
            mapa_romenia,
            heuristica_bucareste,
            mostrar=False
        )

        if caminho:
            print(f'{origem}:', ' -> '.join(caminho))
            print(f'Custo: {custo} km')
        else:
            print(f'{origem}: caminho não encontrado')


# ----- PASSO 4: executar o programa -----

if __name__ == '__main__':
    main()
