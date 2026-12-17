
import unittest

from praktikum_11 import GraphMatrix, GraphList


class TestGraphImplementations(unittest.TestCase):

    def test_adjacency_matrix_undirected(self):
        gm = GraphMatrix(4, directed=False)

        gm.add_edge(0, 1)
        gm.add_edge(1, 2)

        self.assertTrue(gm.is_adjacent(0, 1))
        self.assertTrue(gm.is_adjacent(1, 0))
        self.assertFalse(gm.is_adjacent(0, 3))

        gm.remove_edge(0, 1)

        self.assertFalse(gm.is_adjacent(0, 1))
        self.assertFalse(gm.is_adjacent(1, 0))

    def test_adjacency_matrix_directed(self):
        gm = GraphMatrix(3, directed=True)

        gm.add_edge(0, 1)

        self.assertTrue(gm.is_adjacent(0, 1))
        self.assertFalse(gm.is_adjacent(1, 0))

    def test_graph_list_bfs_and_dfs(self):
        gl = GraphList(directed=False)

        edges = [
            ("Malang", "Surabaya"),
            ("Malang", "Blitar"),
            ("Surabaya", "Gresik"),
            ("Surabaya", "Mojokerto"),
            ("Blitar", "Kediri"),
            ("Mojokerto", "Kediri")
        ]

        for u, v in edges:
            gl.add_edge(u, v)

        bfs_res = gl.bfs("Malang")
        dfs_res = gl.dfs("Malang")

        self.assertEqual(
            bfs_res,
            ["Malang", "Surabaya", "Blitar",
             "Gresik", "Mojokerto", "Kediri"]
        )

        self.assertEqual(
            dfs_res,
            ["Malang", "Surabaya", "Gresik",
             "Mojokerto", "Kediri", "Blitar"]
        )

        self.assertEqual(len(bfs_res), 6)
        self.assertEqual(len(dfs_res), 6)

    def test_invalid_start_vertex(self):
        gl = GraphList()

        gl.add_edge("A", "B")

        with self.assertRaises(ValueError):
            gl.bfs("X")

        with self.assertRaises(ValueError):
            gl.dfs("X")

    def test_cycle_detection(self):

        # Graf yang memiliki siklus
        cyclic_graph = GraphList(directed=False)

        cyclic_graph.add_edge("A", "B")
        cyclic_graph.add_edge("B", "C")
        cyclic_graph.add_edge("C", "A")

        self.assertTrue(
            cyclic_graph.has_cycle_undirected()
        )

        # Graf yang tidak memiliki siklus
        acyclic_graph = GraphList(directed=False)

        acyclic_graph.add_edge("A", "B")
        acyclic_graph.add_edge("B", "C")

        self.assertFalse(
            acyclic_graph.has_cycle_undirected()
        )

    def test_shortest_path_bfs(self):
        gl = GraphList(directed=False)

        gl.add_edge("A", "B")
        gl.add_edge("B", "C")
        gl.add_edge("A", "C")

        self.assertEqual(
            gl.shortest_path_bfs("A", "C"),
            ["A", "C"]
        )

        self.assertEqual(
            gl.shortest_path_bfs("A", "B"),
            ["A", "B"]
        )

        self.assertIsNone(
            gl.shortest_path_bfs("A", "X")
        )


if __name__ == "__main__":
    unittest.main()
