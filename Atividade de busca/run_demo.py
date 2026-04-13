from __future__ import annotations

import sys

from graph_problem import INICIO, OBJETIVO, executar_todos


def main() -> None:
    runs = executar_todos(INICIO, OBJETIVO)
    indices = {
        "bfs": 0,
        "largura": 0,
        "dfs": 1,
        "profundidade": 1,
        "dijkstra": 2,
        "a*": 3,
        "astar": 3,
        "aestrela": 3,
    }

    escolhidos = [a.lower().strip() for a in sys.argv[1:]]
    if escolhidos:
        selecionados = [runs[indices[a]] for a in escolhidos if a in indices]
    else:
        selecionados = runs

    print(f"Problema: caminho de {INICIO} até {OBJETIVO}\n")
    for r in selecionados:
        print(r.name)
        print(f"  Caminho: {' -> '.join(r.path) if r.path else '(sem solução)'}")
        print(f"  Custo: {r.cost}")
        print(f"  Ordem de visita: {', '.join(r.visited_order)}")
        print()


if __name__ == "__main__":
    main()
