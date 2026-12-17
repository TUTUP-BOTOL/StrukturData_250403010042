
from custom_queue import LinkedQueue


class GraphMatrix:
    """Representasi graf menggunakan Adjacency Matrix."""

    def __init__(self, num_vertices, directed=False):
        self.num_vertices = num_vertices
        self.directed = directed

        self.matrix = [
            [0 for _ in range(num_vertices)]
            for _ in range(num_vertices)
        ]

    def add_edge(self, u, v, weight=1):
        """Menambahkan sisi antara dua simpul."""
        self._validate_vertex(u)
        self._validate_vertex(v)

        self.matrix[u][v] = weight

        if not self.directed:
            self.matrix[v][u] = weight

    def remove_edge(self, u, v):
        """Menghapus sisi antara dua simpul."""
        self._validate_vertex(u)
        self._validate_vertex(v)

        self.matrix[u][v] = 0

        if not self.directed:
            self.matrix[v][u] = 0

    def is_adjacent(self, u, v):
        """Memeriksa koneksi langsung antara dua simpul."""
        self._validate_vertex(u)
        self._validate_vertex(v)

        return self.matrix[u][v] != 0

    def _validate_vertex(self, v):
        if not 0 <= v < self.num_vertices:
            raise IndexError(
                f"Indeks simpul {v} di luar jangkauan "
                f"(0..{self.num_vertices - 1})!"
            )

    def display(self):
        """Menampilkan adjacency matrix."""
        for row in self.matrix:
            print(" ".join(f"{val:2d}" for val in row))


class GraphList:
    """Representasi graf menggunakan Adjacency List."""

    def __init__(self, directed=False):
        self.adj_list = {}
        self.directed = directed

    def add_vertex(self, vertex):
        """Menambahkan simpul baru."""
        if vertex not in self.adj_list:
            self.adj_list[vertex] = []

    def add_edge(self, u, v):
        """Menambahkan hubungan antar simpul."""
        self.add_vertex(u)
        self.add_vertex(v)

        if v not in self.adj_list[u]:
            self.adj_list[u].append(v)

        if not self.directed and u not in self.adj_list[v]:
            self.adj_list[v].append(u)

    def bfs(self, start_vertex):
        """Breadth-First Search menggunakan LinkedQueue."""

        if start_vertex not in self.adj_list:
            raise ValueError(
                f"Simpul awal '{start_vertex}' tidak ditemukan!"
            )

        visited = set()
        queue = LinkedQueue()
        result = []

        visited.add(start_vertex)
        queue.enqueue(start_vertex)

        while not queue.is_empty():
            current = queue.dequeue()
            result.append(current)

            for neighbor in self.adj_list[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.enqueue(neighbor)

        return result

    def dfs(self, start_vertex):
        """Depth-First Search menggunakan rekursi."""

        if start_vertex not in self.adj_list:
            raise ValueError(
                f"Simpul awal '{start_vertex}' tidak ditemukan!"
            )

        visited = set()
        result = []

        self._dfs_recursive(start_vertex, visited, result)

        return result

    def _dfs_recursive(self, current, visited, result):
        visited.add(current)
        result.append(current)

        for neighbor in self.adj_list[current]:
            if neighbor not in visited:
                self._dfs_recursive(neighbor, visited, result)

    def has_cycle_undirected(self):
        """Mendeteksi siklus pada graf tak berarah."""

        if self.directed:
            raise ValueError(
                "Metode ini hanya untuk graf tak berarah."
            )

        visited = set()

        def _dfs_cycle(current, parent):
            visited.add(current)

            for neighbor in self.adj_list[current]:

                if neighbor not in visited:
                    if _dfs_cycle(neighbor, current):
                        return True

                elif neighbor != parent:
                    return True

            return False

        for vertex in self.adj_list:
            if vertex not in visited:
                if _dfs_cycle(vertex, None):
                    return True

        return False

    def shortest_path_bfs(self, start, goal):
        """Mencari jalur dengan jumlah hop paling sedikit."""

        if start not in self.adj_list or goal not in self.adj_list:
            return None

        visited = {start}
        queue = LinkedQueue()

        queue.enqueue([start])

        while not queue.is_empty():
            path = queue.dequeue()
            current = path[-1]

            if current == goal:
                return path

            for neighbor in self.adj_list[current]:
                if neighbor not in visited:
                    visited.add(neighbor)

                    new_path = list(path)
                    new_path.append(neighbor)

                    queue.enqueue(new_path)

        return None


if __name__ == "__main__":

    print("===== TUGAS 1: ADJACENCY MATRIX =====")

    graph_matrix = GraphMatrix(5, directed=False)

    matrix_edges = [
        (0, 1),
        (0, 2),
        (1, 3),
        (2, 3),
        (3, 4)
    ]

    for u, v in matrix_edges:
        graph_matrix.add_edge(u, v)

    print("Hasil Adjacency Matrix:")
    graph_matrix.display()

    print("\n===== TUGAS 2: BFS DAN DFS =====")

    graph = GraphList(directed=False)

    city_edges = [
        ("Malang", "Surabaya"),
        ("Malang", "Blitar"),
        ("Surabaya", "Gresik"),
        ("Surabaya", "Mojokerto"),
        ("Blitar", "Kediri"),
        ("Mojokerto", "Kediri")
    ]

    for u, v in city_edges:
        graph.add_edge(u, v)

    print("Adjacency List:")
    for city, neighbors in graph.adj_list.items():
        print(f"{city}: {neighbors}")

    print("\nHasil BFS:", graph.bfs("Malang"))
    print("Hasil DFS:", graph.dfs("Malang"))

    print("\n===== TUGAS 3: CYCLE DETECTION =====")

    print(
        "Apakah terdapat siklus?",
        graph.has_cycle_undirected()
    )

    print("\n===== SHORTEST PATH =====")

    shortest_path = graph.shortest_path_bfs(
        "Malang", "Kediri"
    )

    print("Rute terpendek Malang ke Kediri:", shortest_path)

    if shortest_path is not None:
        print("Jumlah hop:", len(shortest_path) - 1)
