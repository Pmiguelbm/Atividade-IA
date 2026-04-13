import unittest

from graph_problem import COORDENADAS, GRAFO, INICIO, OBJETIVO
from search_algorithms import a_estrela, busca_em_largura, busca_em_profundidade, dijkstra


class TestSearchAlgorithms(unittest.TestCase):
    def test_bfs_finds_path(self) -> None:
        r = busca_em_largura(GRAFO, INICIO, OBJETIVO)
        self.assertEqual(r.path[0], INICIO)
        self.assertEqual(r.path[-1], OBJETIVO)
        self.assertEqual(r.cost, 4.0)

    def test_dfs_finds_path(self) -> None:
        r = busca_em_profundidade(GRAFO, INICIO, OBJETIVO)
        self.assertEqual(r.path[0], INICIO)
        self.assertEqual(r.path[-1], OBJETIVO)
        self.assertGreaterEqual(r.cost, 1.0)

    def test_dijkstra_cost(self) -> None:
        r = dijkstra(GRAFO, INICIO, OBJETIVO)
        self.assertEqual(r.path[0], INICIO)
        self.assertEqual(r.path[-1], OBJETIVO)
        self.assertAlmostEqual(r.cost, 8.6, places=6)

    def test_astar_cost(self) -> None:
        r = a_estrela(GRAFO, COORDENADAS, INICIO, OBJETIVO)
        self.assertEqual(r.path[0], INICIO)
        self.assertEqual(r.path[-1], OBJETIVO)
        self.assertAlmostEqual(r.cost, 8.6, places=6)


if __name__ == "__main__":
    unittest.main()
