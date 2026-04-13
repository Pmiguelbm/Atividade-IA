from __future__ import annotations

import heapq
import math
from collections import deque
from collections.abc import Hashable
from dataclasses import dataclass
from typing import Deque, Dict, Iterable, List, Mapping, Optional, Sequence, Tuple, TypeVar, Union

Node = TypeVar("Node", bound=Hashable)


Adjacency = Mapping[Node, Union[Mapping[Node, float], Sequence[Node]]]


def _neighbors_with_weights(graph: Adjacency[Node], node: Node) -> Iterable[Tuple[Node, float]]:
    raw = graph.get(node, {})
    if isinstance(raw, Mapping):
        for n, w in raw.items():
            yield n, float(w)
    else:
        for n in raw:
            yield n, 1.0


def _reconstruct_path(came_from: Mapping[Node, Optional[Node]], start: Node, goal: Node) -> List[Node]:
    if start == goal:
        return [start]
    if goal not in came_from:
        return []
    path: List[Node] = []
    cur: Optional[Node] = goal
    while cur is not None:
        path.append(cur)
        cur = came_from.get(cur)
    path.reverse()
    if not path or path[0] != start:
        return []
    return path


@dataclass(frozen=True)
class SearchResult:
    path: List[Node]
    visited_order: List[Node]
    cost: float


def breadth_first_search(graph: Adjacency[Node], start: Node, goal: Node) -> SearchResult[Node]:
    queue: Deque[Node] = deque([start])
    came_from: Dict[Node, Optional[Node]] = {start: None}
    visited_order: List[Node] = []

    while queue:
        cur = queue.popleft()
        visited_order.append(cur)
        if cur == goal:
            break
        for nxt, _w in _neighbors_with_weights(graph, cur):
            if nxt in came_from:
                continue
            came_from[nxt] = cur
            queue.append(nxt)

    path = _reconstruct_path(came_from, start, goal)
    cost = float(max(0, len(path) - 1)) if path else math.inf
    return SearchResult(path=path, visited_order=visited_order, cost=cost)


def depth_first_search(graph: Adjacency[Node], start: Node, goal: Node) -> SearchResult[Node]:
    stack: List[Node] = [start]
    came_from: Dict[Node, Optional[Node]] = {start: None}
    visited_order: List[Node] = []

    while stack:
        cur = stack.pop()
        if cur in visited_order:
            continue
        visited_order.append(cur)
        if cur == goal:
            break

        neighbors = [n for n, _w in _neighbors_with_weights(graph, cur)]
        for nxt in reversed(neighbors):
            if nxt in came_from:
                continue
            came_from[nxt] = cur
            stack.append(nxt)

    path = _reconstruct_path(came_from, start, goal)
    cost = float(max(0, len(path) - 1)) if path else math.inf
    return SearchResult(path=path, visited_order=visited_order, cost=cost)


def dijkstra(graph: Adjacency[Node], start: Node, goal: Node) -> SearchResult[Node]:
    dist: Dict[Node, float] = {start: 0.0}
    came_from: Dict[Node, Optional[Node]] = {start: None}
    visited_order: List[Node] = []
    pq: List[Tuple[float, Node]] = [(0.0, start)]
    settled: set[Node] = set()

    while pq:
        d, cur = heapq.heappop(pq)
        if cur in settled:
            continue
        settled.add(cur)
        visited_order.append(cur)
        if cur == goal:
            break
        for nxt, w in _neighbors_with_weights(graph, cur):
            nd = d + float(w)
            if nd < dist.get(nxt, math.inf):
                dist[nxt] = nd
                came_from[nxt] = cur
                heapq.heappush(pq, (nd, nxt))

    path = _reconstruct_path(came_from, start, goal)
    cost = dist.get(goal, math.inf)
    return SearchResult(path=path, visited_order=visited_order, cost=cost)


def a_star(
    graph: Adjacency[Node],
    coords: Mapping[Node, Tuple[float, float]],
    start: Node,
    goal: Node,
) -> SearchResult[Node]:
    def h(n: Node) -> float:
        (x1, y1) = coords[n]
        (x2, y2) = coords[goal]
        return math.hypot(x1 - x2, y1 - y2)

    g_score: Dict[Node, float] = {start: 0.0}
    came_from: Dict[Node, Optional[Node]] = {start: None}
    visited_order: List[Node] = []
    open_pq: List[Tuple[float, float, Node]] = [(h(start), 0.0, start)]
    settled: set[Node] = set()

    while open_pq:
        f, g, cur = heapq.heappop(open_pq)
        if cur in settled:
            continue
        settled.add(cur)
        visited_order.append(cur)
        if cur == goal:
            break

        for nxt, w in _neighbors_with_weights(graph, cur):
            tentative = g + float(w)
            if tentative < g_score.get(nxt, math.inf):
                g_score[nxt] = tentative
                came_from[nxt] = cur
                heapq.heappush(open_pq, (tentative + h(nxt), tentative, nxt))

    path = _reconstruct_path(came_from, start, goal)
    cost = g_score.get(goal, math.inf)
    return SearchResult(path=path, visited_order=visited_order, cost=cost)


GrafoAdjacencia = Adjacency
ResultadoBusca = SearchResult


def busca_em_largura(grafo: Adjacency[Node], inicio: Node, objetivo: Node) -> SearchResult[Node]:
    return breadth_first_search(grafo, inicio, objetivo)


def busca_em_profundidade(grafo: Adjacency[Node], inicio: Node, objetivo: Node) -> SearchResult[Node]:
    return depth_first_search(grafo, inicio, objetivo)


def a_estrela(
    grafo: Adjacency[Node],
    coordenadas: Mapping[Node, Tuple[float, float]],
    inicio: Node,
    objetivo: Node,
) -> SearchResult[Node]:
    return a_star(grafo, coordenadas, inicio, objetivo)
