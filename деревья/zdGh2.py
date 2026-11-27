class Node:
    def __init__(self, key):
        self.data = key
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        if node is None:
            return Node(key)
        if key < node.data:
            node.left = self._insert(node.left, key)
        elif key > node.data:
            node.right = self._insert(node.right, key)
        return node

    def print_forks(self):
        self._print_forks(self.root)

    def _print_forks(self, node):
        if node is None:
            return
        self._print_forks(node.left)
        if node.left is not None and node.right is not None:
            print(node.data)
        self._print_forks(node.right)


if __name__ == "__main__":
    bst = BinarySearchTree()
    numbers = [int(x) for x in input().split()][:-1]
    for number in numbers:
        bst.insert(number)
    bst.print_forks()
