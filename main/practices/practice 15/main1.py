class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, key):
        if self.root is None:
            self.root = Node(key)
        else:
            self._insert(self.root, key)

    def _insert(self, node, key):
        if key < node.key:
            if node.left is None:
                node.left = Node(key)
            else:
                self._insert(node.left, key)
        elif key > node.key:
            if node.right is None:
                node.right = Node(key)
            else:
                self._insert(node.right, key)

    def search(self, key):
        current = self.root

        while current:
            if current.key == key:
                return True
            elif key < current.key:
                current = current.left
            else:
                current = current.right

        return False

    def inorder(self, node):
        if node:
            self.inorder(node.left)
            print(node.key, end=" ")
            self.inorder(node.right)

    def preorder(self, node):
        if node:
            print(node.key, end=" ")
            self.preorder(node.left)
            self.preorder(node.right)

    def postorder(self, node):
        if node:
            self.postorder(node.left)
            self.postorder(node.right)
            print(node.key, end=" ")


if __name__ == "__main__":
    bst = BST()

    numbers = [10, 5, 15, 10, 1, 7, 12, 18]

    for num in numbers:
        bst.insert(num)

    print("Пошук числа 7:", bst.search(7))
    print("Пошук числа 99:", bst.search(99))

    print("Центричний обхід (In-Order):")
    bst.inorder(bst.root)

    print("\nПрямий обхід (Pre-Order):")
    bst.preorder(bst.root)

    print("\nЗворотний обхід (Post-Order):")
    bst.postorder(bst.root)
