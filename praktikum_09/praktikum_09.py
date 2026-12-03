# from custom_queue import LinkedQueue
# class TreeNode:
#     """Representasi simpul tunggal pada Binary Tree."""
#     def __init__(self, data):
#         self.data = data
#         self.left = None
#         self.right = None
# class BinaryTree:
#     """Implementasi Binary Tree Kustom dari Nol."""
#     def __init__(self, root_data=None):
#         self.root = TreeNode(root_data) if root_data is not None else None
#     # --- LENGKAPI 3 METODE ANALISIS PROPERTI DI BAWAH INI ---
#     def get_height(self, node):
#         """
#         Menghitung tinggi pohon berdasarkan jumlah edge (garis) terpanjang.
#         Catatan: Pohon kosong memiliki tinggi -1; pohon hanya root memiliki
#         tinggi 0.
#         """
#         if node is None:
#             return -1
#         left_height = self.get_height(node.left)
#         right_height = self.get_height(node.right)
#         return 1 + max(left_height, right_height)
#     def count_nodes(self, node):
#         """Menghitung jumlah total simpul (node) dalam pohon."""
#         if node is None:
#             return 0
#         return 1 + self.count_nodes(node.left) + self.count_nodes(node.right)
#     def count_leaves(self, node):
#         """Menghitung jumlah simpul daun (leaf node tanpa anak)."""
#         if node is None:
#             return 0
#         if node.left is None and node.right is None:
#             return 1
#         return self.count_leaves(node.left) + self.count_leaves(node.right)

from praktikum_09.custom_queue import LinkedQueue


class TreeNode:
    """Representasi simpul tunggal pada Binary Tree."""

    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BinaryTree:
    """Implementasi Binary Tree Kustom dari Nol."""

    def __init__(self, root_data=None):
        self.root = TreeNode(root_data) if root_data is not None else None

    # --- TUGAS 1: ANALISIS PROPERTI STRUKTURAL ---
    def get_height(self, node):
        """Menghitung tinggi pohon berdasarkan jumlah edge terpanjang."""
        if node is None:
            return -1
        left_height = self.get_height(node.left)
        right_height = self.get_height(node.right)
        return 1 + max(left_height, right_height)

    def count_nodes(self, node):
        """Menghitung jumlah total simpul (node) dalam pohon."""
        if node is None:
            return 0
        return 1 + self.count_nodes(node.left) + self.count_nodes(node.right)

    def count_leaves(self, node):
        """Menghitung jumlah simpul daun (leaf node tanpa anak)."""
        if node is None:
            return 0
        if node.left is None and node.right is None:
            return 1
        return self.count_leaves(node.left) + self.count_leaves(node.right)

    # --- TUGAS 2: ALGORITMA TRAVERSAL DFS ---
    def preorder_traversal(self, node, result=None):
        """Penelusuran NLR (Node -> Left -> Right)."""
        if result is None:
            result = []
        if node is not None:
            result.append(node.data)
            self.preorder_traversal(node.left, result)
            self.preorder_traversal(node.right, result)
        return result

    def inorder_traversal(self, node, result=None):
        """Penelusuran LNR (Left -> Node -> Right)."""
        if result is None:
            result = []
        if node is not None:
            self.inorder_traversal(node.left, result)
            result.append(node.data)
            self.inorder_traversal(node.right, result)
        return result

    def postorder_traversal(self, node, result=None):
        """Penelusuran LRN (Left -> Right -> Node)."""
        if result is None:
            result = []
        if node is not None:
            self.postorder_traversal(node.left, result)
            self.postorder_traversal(node.right, result)
            result.append(node.data)
        return result

    # --- TUGAS 3: ALGORITMA TRAVERSAL BFS ---
    def level_order_traversal(self):
        """Penelusuran BFS (Level demi Level) menggunakan LinkedQueue kustom."""
        if self.root is None:
            return []

        result = []
        queue = LinkedQueue()
        queue.enqueue(self.root)

        while not queue.is_empty():
            current = queue.dequeue()
            result.append(current.data)

            if current.left is not None:
                queue.enqueue(current.left)
            if current.right is not None:
                queue.enqueue(current.right)

        return result


# --- FUNGSI STUDI KASUS TUGAS 2: KALKULASI UKURAN DIREKTORI ---
def calculate_total_size(node):
    """Menghitung total ukuran direktori dengan pendekatan Post-Order (LRN)."""
    if node is None:
        return 0
    left_size = calculate_total_size(node.left)
    right_size = calculate_total_size(node.right)
    # node.data diasumsikan berupa tuple (nama_item, ukuran_kb) atau angka ukuran
    current_size = node.data[1] if isinstance(node.data, tuple) else node.data
    return left_size + right_size + current_size


# --- FUNGSI TUGAS 3: REKONSTRUKSI POHON ---
def build_tree_from_traversal(preorder_list, inorder_list):
    """Merekonstruksi Binary Tree dari urutan Pre-Order dan In-Order."""
    if not preorder_list or not inorder_list:
        return None

    root_val = preorder_list[0]
    root = TreeNode(root_val)

    mid_idx = inorder_list.index(root_val)

    root.left = build_tree_from_traversal(
        preorder_list[1 : mid_idx + 1],
        inorder_list[:mid_idx],
    )
    root.right = build_tree_from_traversal(
        preorder_list[mid_idx + 1 :],
        inorder_list[mid_idx + 1 :],
    )

    return root


if __name__ == "__main__":
    # 1. Membangun pohon utama Tugas 1
    tree = BinaryTree("A")
    tree.root.left = TreeNode("B")
    tree.root.right = TreeNode("C")
    tree.root.left.left = TreeNode("D")
    tree.root.left.right = TreeNode("E")
    tree.root.right.right = TreeNode("F")

    print("=== TUGAS 1: PROPERTI STRUKTURAL POHON ===")
    print(f"Tinggi Pohon (Height) : {tree.get_height(tree.root)}")      # Output: 2
    print(f"Jumlah Total Simpul   : {tree.count_nodes(tree.root)}")     # Output: 6
    print(f"Jumlah Simpul Daun    : {tree.count_leaves(tree.root)}")    # Output: 3

    print("\n=== TUGAS 2: TRAVERSAL DFS & STUDI KASUS DIREKTORI ===")
    print(f"Pre-Order  : {tree.preorder_traversal(tree.root)}")
    print(f"In-Order   : {tree.inorder_traversal(tree.root)}")
    print(f"Post-Order : {tree.postorder_traversal(tree.root)}")

    # Hierarki Direktori Sistem File
    dir_tree = BinaryTree(("Root", 0))
    dir_tree.root.left = TreeNode(("Dokumen", 0))
    dir_tree.root.right = TreeNode(("Media", 0))
    dir_tree.root.left.left = TreeNode(("Skripsi.pdf", 2400))
    dir_tree.root.left.right = TreeNode(("Laporan.docx", 600))
    dir_tree.root.right.left = TreeNode(("Video_Demo.mp4", 15000))

    total_kb = calculate_total_size(dir_tree.root)
    print(f"Total Ukuran Direktori Root: {total_kb} KB")                # Output: 18000 KB

    print("\n=== TUGAS 3: TRAVERSAL BFS & REKONSTRUKSI POHON ===")
    print(f"Level-Order (BFS): {tree.level_order_traversal()}")

    pre_seq = ["A", "B", "D", "E", "C", "F"]
    in_seq = ["D", "B", "E", "A", "C", "F"]
    reconstructed_root = build_tree_from_traversal(pre_seq, in_seq)

    reconstructed_tree = BinaryTree()
    reconstructed_tree.root = reconstructed_root
    print(
        "Post-Order Rekonstruksi:",
        reconstructed_tree.postorder_traversal(reconstructed_tree.root),
    )