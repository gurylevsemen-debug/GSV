class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

root = None
for x in map(int, input("Введите числа через пробел, завершив последовательность нулём: ").split()):
    if x == 0:
        break
    if root is None:
        root = Node(x)
        continue
    node = root
    while True:
        if x == node.value:
            break
        if x < node.value:
            if node.left is None:
                node.left = Node(x)
                break
            node = node.left
        else:
            if node.right is None:
                node.right = Node(x)
                break
            node = node.right

stack = []
node = root
while stack or node is not None:
    while node is not None:
        stack.append(node)
        node = node.left
    node = stack.pop()
    if (node.left is None) != (node.right is None):
        print(node.value)
    node = node.right
