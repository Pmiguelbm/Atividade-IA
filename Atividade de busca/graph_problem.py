from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Mapping, Tuple

from search_algorithms import a_estrela, busca_em_largura, busca_em_profundidade, dijkstra


Node = str


COORDENADAS: Mapping[Node, Tuple[float, float]] = {
    "A": (0.0, 0.0),
    "B": (2.0, 1.0),
    "C": (2.0, -1.0),
    "D": (4.0, 1.0),
    "E": (4.0, -1.0),
    "F": (6.0, 0.0),
    "G": (8.0, 0.0),
}


GRAFO: Mapping[Node, Mapping[Node, float]] = {
    "A": {"B": 2.3, "C": 2.3},
    "B": {"A": 2.3, "C": 2.0, "D": 2.0, "E": 3.6},
    "C": {"A": 2.3, "B": 2.0, "E": 2.0, "D": 3.6},
    "D": {"B": 2.0, "E": 2.0, "F": 2.3},
    "E": {"C": 2.0, "D": 2.0, "F": 2.3, "B": 3.6},
    "F": {"D": 2.3, "E": 2.3, "G": 2.0},
    "G": {"F": 2.0},
}


INICIO: Node = "A"
OBJETIVO: Node = "G"


@dataclass(frozen=True)
class ExecucaoAlgoritmo:
    name: str
    path: List[Node]
    visited_order: List[Node]
    cost: float


def executar_todos(inicio: Node = INICIO, objetivo: Node = OBJETIVO) -> List[ExecucaoAlgoritmo]:
    bfs = busca_em_largura(GRAFO, inicio, objetivo)
    dfs = busca_em_profundidade(GRAFO, inicio, objetivo)
    dij = dijkstra(GRAFO, inicio, objetivo)
    ast = a_estrela(GRAFO, COORDENADAS, inicio, objetivo)

    return [
        ExecucaoAlgoritmo("BFS (Busca em Largura)", bfs.path, bfs.visited_order, bfs.cost),
        ExecucaoAlgoritmo("DFS (Busca em Profundidade)", dfs.path, dfs.visited_order, dfs.cost),
        ExecucaoAlgoritmo("Dijkstra", dij.path, dij.visited_order, dij.cost),
        ExecucaoAlgoritmo("A* (A-estrela)", ast.path, ast.visited_order, ast.cost),
    ]


COORDS = COORDENADAS
GRAPH = GRAFO
START = INICIO
GOAL = OBJETIVO
AlgorithmRun = ExecucaoAlgoritmo
run_all = executar_todos
