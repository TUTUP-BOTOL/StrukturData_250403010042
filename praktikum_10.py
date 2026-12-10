from platform import node


# class BSTNode:
#     """Representasi satu simpul pada Binary Search Tree di memori Heap."""
#     def __init__(self, key):
#         self.key = key
#         self.left = None
#         self.right = None
# class BinarySearchTree:
#     """Implementasi Binary Search Tree (BST) Kustom dari Nol."""
#     def __init__(self):
#         self.root = None
#     def insert(self, key):
#         """Antarmuka publik untuk menyisipkan kunci baru ke BST."""
#         self.root = self._insert_recursive(self.root, key)
#     def _insert_recursive(self, node, key):
#         if node is None:
#             return BSTNode(key)
#         if key < node.key:
#             node.left = self._insert_recursive(node.left, key)
#         elif key > node.key:
#             node.right = self._insert_recursive(node.right, key)
#         return node
#     def search(self, key):
#         """Mencari apakah kunci ada di dalam BST. Mengembalikan True/False."""
#         return self._search_recursive(self.root, key)
#     def _search_recursive(self, node, key):
#         if node is None:
#             return False
#         if key == node.key:
#             return True
#         elif key < node.key:
#             return self._search_recursive(node.left, key)
#         else:
#             return self._search_recursive(node.right, key)
#     def inorder_traversal(self):
#         """Mengembalikan daftar kunci terurut ascending (L-N-R)."""
#         result = []
#         self._inorder_recursive(self.root, result)
#         return result
#     def _inorder_recursive(self, node, result):
#         if node is not None:
#             self._inorder_recursive(node.left, result)
#             result.append(node.key)
#             self._inorder_recursive(node.right, result)
#     # tugas 2
#     def find_min_node(self, node):
#         """Mencari simpul dengan nilai kunci terkecil pada suatu subtree."""
#         current = node
#         while current is not None and current.left is not None:
#             current = current.left
#         return current
#     def delete(self, key):
#         """Antarmuka publik untuk menghapus simpul berdasarkan kunci."""
#         self.root = self._delete_recursive(self.root, key)
#     def _delete_recursive(self, node, key):
#         if node is None:
#             return None
#         # 1. Telusuri posisi simpul yang akan dihapus
#         if key < node.key:
#             node.left = self._delete_recursive(node.left, key)
#         elif key > node.key:
#             node.right = self._delete_recursive(node.right, key)
#         else:
#         # Simpul ditemukan! Tangani 3 kasus penghapusan:
#         # Kasus 1 (0 anak) & Kasus 2 (1 anak kanan)
#             if node.left is None:
#                 return node.right
#             # Kasus 2 (1 anak kiri)
#             elif node.right is None:
#                 return node.left
#         # Kasus 3 (2 anak): Cari In-Order Successor di subtree kanan
#             successor = self.find_min_node(node.right)
#             node.key = successor.key
#             node.right = self._delete_recursive(node.right, successor.key)
#         return node

#     #tugas 3
#     def get_height(self, node):
#         """Menghitung tinggi pohon (jumlah edge terpanjang). Kosong = -1."""
#         if node is None:
#             return -1
#         return 1 + max(self.get_height(node.left), self.get_height(node.right))
#     def get_balance_factor(self, node):
#         """Menghitung Balance Factor AVL = Height(Left) - Height(Right)."""
#         if node is None:
#             return 0
#         return self.get_height(node.left) - self.get_height(node.right)
#     # --- FUNGSI ROTASI AVL TREE ---
#     def right_rotate(z):
#         """Melakukan Single Right Rotation untuk mengatasi kasus Left-Left
#         (LL)."""
#         y = z.left
#         t3 = y.right
#         # Lakukan rotasi pointer
#         y.right = z
#         z.left = t3
#         return self.get_height(node.left) - self.get_height(node.right)
#     # --- FUNGSI ROTASI AVL TREE ---
#     def right_rotate(z):
#         """Melakukan Single Right Rotation untuk mengatasi kasus Left-Left
#         (LL)."""
#         y = z.left
#         t3 = y.right
#         # Lakukan rotasi pointer
#         y.right = z
#         z.left = t3
#         return y
#     def left_rotate(z):
#         """Melakukan Single Left Rotation untuk mengatasi kasus Right-Right
#         (RR)."""
#         y = z.right
#         t2 = y.left
#         # Lakukan rotasi pointer
#         y.left = z
#         z.right = t2
#         return y





class BSTNode:
    """Representasi satu simpul pada Binary Search Tree."""
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None



class BSTNode:
    """Representasi satu simpul pada Binary Search Tree."""

    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BinarySearchTree:
    """Implementasi Binary Search Tree (BST) dan simulasi AVL."""

    def __init__(self):
        self.root = None

    # ==============================
    # TUGAS 1: INSERT, SEARCH, INORDER
    # ==============================

    def insert(self, key):
        self.root = self._insert_recursive(self.root, key)

    def _insert_recursive(self, node, key):
        if node is None:
            return BSTNode(key)

        if key < node.key:
            node.left = self._insert_recursive(node.left, key)
        elif key > node.key:
            node.right = self._insert_recursive(node.right, key)

        return node

    def search(self, key):
        return self._search_recursive(self.root, key)

    def _search_recursive(self, node, key):
        if node is None:
            return False

        if key == node.key:
            return True
        elif key < node.key:
            return self._search_recursive(node.left, key)
        else:
            return self._search_recursive(node.right, key)

    def inorder_traversal(self):
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, node, result):
        if node is not None:
            self._inorder_recursive(node.left, result)
            result.append(node.key)
            self._inorder_recursive(node.right, result)

    # ==============================
    # TUGAS 2: DELETE NODE
    # ==============================

    def find_min_node(self, node):
        """Mencari simpul dengan nilai terkecil."""

        current = node

        while current is not None and current.left is not None:
            current = current.left

        return current

    def delete(self, key):
        """Menghapus simpul berdasarkan kunci."""

        self.root = self._delete_recursive(self.root, key)

    def _delete_recursive(self, node, key):
        if node is None:
            return None

        if key < node.key:
            node.left = self._delete_recursive(node.left, key)

        elif key > node.key:
            node.right = self._delete_recursive(node.right, key)

        else:
            # Kasus 1 dan 2: Tidak memiliki anak kiri
            if node.left is None:
                return node.right

            # Kasus 2: Tidak memiliki anak kanan
            elif node.right is None:
                return node.left

            # Kasus 3: Memiliki dua anak
            successor = self.find_min_node(node.right)

            node.key = successor.key

            node.right = self._delete_recursive(
                node.right, successor.key
            )

        return node

    # ==============================
    # TUGAS 3: HEIGHT DAN BALANCE FACTOR
    # ==============================

    def get_height(self, node):
        """Menghitung tinggi pohon. Kosong = -1."""

        if node is None:
            return -1

        return 1 + max(
            self.get_height(node.left),
            self.get_height(node.right)
        )

    def get_balance_factor(self, node):
        """Menghitung Balance Factor AVL."""

        if node is None:
            return 0

        return (
            self.get_height(node.left)
            - self.get_height(node.right)
        )

    # ==============================
    # TUGAS 3: ROTASI AVL TREE
    # ==============================

    def right_rotate(self, z):
        """Single Right Rotation untuk kasus LL."""

        y = z.left
        t3 = y.right

        y.right = z
        z.left = t3

        return y

    def left_rotate(self, z):
        """Single Left Rotation untuk kasus RR."""

        y = z.right
        t2 = y.left

        y.left = z
        z.right = t2

        return y


# ==========================================
# PROGRAM UTAMA
# ==========================================

if __name__ == "__main__":

    # ======================================
    # HASIL TUGAS 1
    # ======================================

    print("========== HASIL TUGAS 1 ==========\n")

    bst = BinarySearchTree()

    angka = [50, 30, 70, 20, 40, 60, 80]

    for nilai in angka:
        bst.insert(nilai)

    print("Hasil Inorder Traversal:", bst.inorder_traversal())
    print("Pencarian 40:", bst.search(40))
    print("Pencarian 99:", bst.search(99))

    # ======================================
    # HASIL TUGAS 2
    # ======================================

    print("\n========== HASIL TUGAS 2 ==========\n")

    bst = BinarySearchTree()

    angka = [50, 30, 70, 20, 40, 60, 80]

    for nilai in angka:
        bst.insert(nilai)

    print("Data awal BST:", bst.inorder_traversal())

    print("\nMenghapus angka 20")
    bst.delete(20)
    print("Inorder setelah menghapus 20:", bst.inorder_traversal())

    print("\nMenghapus angka 30")
    bst.delete(30)
    print("Inorder setelah menghapus 30:", bst.inorder_traversal())

    print("\nMenghapus angka 50")
    bst.delete(50)
    print("Inorder setelah menghapus 50:", bst.inorder_traversal())

    print("Root BST yang baru:", bst.root.key)

    # ======================================
    # HASIL TUGAS 3
    # ======================================

    print("\n========== HASIL TUGAS 3 ==========\n")

    # Eksperimen 1: Pohon seimbang

    bst_balanced = BinarySearchTree()

    data_balanced = [40, 20, 60, 10, 30, 50, 70]

    for nilai in data_balanced:
        bst_balanced.insert(nilai)

    print("=== POHON SEIMBANG ===")
    print("Data:", bst_balanced.inorder_traversal())
    print("Tinggi pohon:",
          bst_balanced.get_height(bst_balanced.root))
    print("Balance Factor root:",
          bst_balanced.get_balance_factor(bst_balanced.root))

    # Eksperimen 2: Pohon tidak seimbang

    bst_skewed = BinarySearchTree()

    data_skewed = [10, 20, 30, 40, 50, 60, 70]

    for nilai in data_skewed:
        bst_skewed.insert(nilai)

    print("\n=== POHON TIDAK SEIMBANG ===")
    print("Data:", bst_skewed.inorder_traversal())
    print("Tinggi pohon:",
          bst_skewed.get_height(bst_skewed.root))
    print("Balance Factor root:",
          bst_skewed.get_balance_factor(bst_skewed.root))

    # Eksperimen 3: Simulasi rotasi AVL

    print("\n=== SIMULASI ROTASI AVL ===")

    # Rotasi pada simpul 10
    bst_skewed.root = bst_skewed.left_rotate(bst_skewed.root)

    # Rotasi pada simpul 30
    bst_skewed.root.right = bst_skewed.left_rotate(
        bst_skewed.root.right
    )

    # Rotasi pada simpul 50
    bst_skewed.root.right.right = bst_skewed.left_rotate(
        bst_skewed.root.right.right
    )

    # Rotasi pada root 20
    bst_skewed.root = bst_skewed.left_rotate(bst_skewed.root)

    print("Data setelah rotasi:", bst_skewed.inorder_traversal())
    print("Root setelah rotasi:", bst_skewed.root.key)
    print("Tinggi pohon setelah rotasi:",
          bst_skewed.get_height(bst_skewed.root))
    print("Balance Factor root setelah rotasi:",
          bst_skewed.get_balance_factor(bst_skewed.root))

