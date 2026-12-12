from collections import deque

class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


def bfs(root):
    if root is None:
        return

    queue = deque([root])

    while queue:
        node = queue.popleft()
        print(node.key, end=" ")

        if node.left:
            queue.append(node.left)

        if node.right:
            queue.append(node.right)


def height(root):
    if root is None:
        return 0

    return 1 + max(height(root.left), height(root.right))


if __name__ == '__main__':
    root = Node(50)
    root.left = Node(30)
    root.right = Node(70)
    root.left.left = Node(20)
    root.left.right = Node(40)
    root.right.left = Node(60)
    root.right.right = Node(80)

    print("Обхід у ширину (BFS):")
    bfs(root)

    print("\nВисота дерева:", height(root))
