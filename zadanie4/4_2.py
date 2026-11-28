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

heights = {None: 0}
stack = [(root, False)]
balanced = True
while stack:
    node, visited = stack.pop()
    if node is None:
        continue
    if not visited:
        stack.append((node, True))
        stack.append((node.right, False))
        stack.append((node.left, False))
    else:
        left = heights[node.left]
        right = heights[node.right]
        if abs(left - right) > 1:
            balanced = False
            break
        heights[node] = max(left, right) + 1
print('YES' if balanced else 'NO')
