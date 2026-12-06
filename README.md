# Busca A* no Mapa da Romênia

Projeto desenvolvido para a disciplina de Engenharia de Software, com o objetivo de estudar e implementar o algoritmo de busca A* utilizando o mapa da Romênia.

## Objetivo

Implementar o algoritmo A* para encontrar o caminho de menor custo entre cidades da Romênia, utilizando o custo real do percurso e a heurística de distância até Bucareste.

A função de avaliação utilizada é:

**f(n) = g(n) + h(n)**

- **g(n):** custo real do caminho percorrido.
- **h(n):** estimativa da distância até Bucareste.
- **f(n):** custo estimado total do caminho.

## Como executar

É necessário ter Python instalado.

No terminal, dentro da pasta do projeto, execute:

```bash
python a_estrela.py
```

## Resultado principal

A busca A* encontra o seguinte caminho:

**Arad → Sibiu → Rimnicu Vilcea → Pitesti → Bucharest**

- Custo total: **418 km**
- Quantidade de estradas: **4**
- Iterações realizadas: **6**

O resultado corresponde ao esperado no material de referência.

## Arquivos do projeto

| Arquivo | Descrição |
|---|---|
| `mapa.py` | Dados do mapa e heurísticas