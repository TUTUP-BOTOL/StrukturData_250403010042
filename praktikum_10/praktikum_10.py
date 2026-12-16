
class BSTNode:
    """Representasi satu simpul Binary Search Tree."""

    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BinarySearchTree:
    """Implementasi Binary Search Tree dari nol."""

    def __init__(self):
        self.root = None

    def insert(self, key):
        """Menyisipkan data ke dalam BST."""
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
        """Mencari data dan mengembalikan True atau False."""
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
        """Menghasilkan data secara ascending."""
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, node, result):
        if node is not None:
            self._inorder_recursive(node.left, result)
            result.append(node.key)
            self._inorder_recursive(node.right, result)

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
            # Kasus 1: Tidak mempunyai anak
            # Kasus 2: Hanya mempunyai anak kanan
            if node.left is None:
                return node.right

            # Kasus 2: Hanya mempunyai anak kiri
            elif node.right is None:
                return node.left

            # Kasus 3: Mempunyai dua anak
            # Menggunakan In-Order Successor
            successor = self.find_min_node(node.right)

            node.key = successor.key

            node.right = self._delete_recursive(
                node.right, successor.key
            )

        return node

    def get_height(self, node):
        """Menghitung tinggi pohon. Pohon kosong memiliki tinggi -1."""
        if node is None:
            return -1

        return 1 + max(
            self.get_height(node.left),
            self.get_height(node.right)
        )

    def get_balance_factor(self, node):
        """Menghitung Balance Factor."""
        if node is None:
            return 0

        return (
            self.get_height(node.left)
            - self.get_height(node.right)
        )


def right_rotate(z):
    """Rotasi kanan untuk menangani kasus Left-Left (LL)."""
    if z is None or z.left is None:
        return z

    y = z.left
    t3 = y.right

    y.right = z
    z.left = t3

    return y


def left_rotate(z):
    """Rotasi kiri untuk menangani kasus Right-Right (RR)."""
    if z is None or z.right is None:
        return z

    y = z.right
    t2 = y.left

    y.left = z
    z.right = t2

    return y


if __name__ == "__main__":

    print("===== TUGAS 1: INSERT DAN SEARCH =====")

    bst = BinarySearchTree()

    data = [50, 30, 70, 20, 40, 60, 80]

    for value in data:
        bst.insert(value)

    print("Data Inorder:", bst.inorder_traversal())
    print("Search 40:", bst.search(40))
    print("Search 99:", bst.search(99))

    print("\n===== TUGAS 2: DELETE =====")

    bst.delete(20)
    print("Setelah menghapus 20:", bst.inorder_traversal())

    bst.delete(30)
    print("Setelah menghapus 30:", bst.inorder_traversal())

    bst.delete(50)
    print("Setelah menghapus 50:", bst.inorder_traversal())
    print("Root baru:", bst.root.key)

    print("\n===== TUGAS 3: BALANCED VS SKEWED =====")

    bst_balanced = BinarySearchTree()

    for value in [40, 20, 60, 10, 30, 50, 70]:
        bst_balanced.insert(value)

    print("Balanced Tree:")
    print("Inorder:", bst_balanced.inorder_traversal())
    print("Height:", bst_balanced.get_height(bst_balanced.root))
    print(
        "Balance Factor:",
        bst_balanced.get_balance_factor(bst_balanced.root)
    )

    bst_skewed = BinarySearchTree()

    for value in [10, 20, 30, 40, 50, 60, 70]:
        bst_skewed.insert(value)

    print("\nSkewed Tree:")
    print("Inorder:", bst_skewed.inorder_traversal())
    print("Height:", bst_skewed.get_height(bst_skewed.root))
    print(
        "Balance Factor:",
        bst_skewed.get_balance_factor(bst_skewed.root)
    )

    print("\n===== SIMULASI ROTASI AVL =====")

    # Simulasi Right Rotation (LL)
    root_ll = BSTNode(30)
    root_ll.left = BSTNode(20)
    root_ll.left.left = BSTNode(10)

    new_root_ll = right_rotate(root_ll)

    print("Hasil Right Rotation:", [
        new_root_ll.key,
        new_root_ll.left.key,
        new_root_ll.right.key
    ])

    # Simulasi Left Rotation (RR)
    root_rr = BSTNode(10)
    root_rr.right = BSTNode(20)
    root_rr.right.right = BSTNode(30)

    new_root_rr = left_rotate(root_rr)

    print("Hasil Left Rotation:", [
        new_root_rr.key,
        new_root_rr.left.key,
        new_root_rr.right.key
    ])
