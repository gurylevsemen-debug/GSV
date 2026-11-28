n = int(input("Введите количество элементов N: "))
a = list(map(int, input("Введите элементы массива через пробел: ").split()))
result = [-1] * n
stack = []
for i in range(n - 1, -1, -1):
    while stack and a[stack[-1]] >= a[i]:
        stack.pop()
    if stack:
        result[i] = stack[-1]
    stack.append(i)
print(*result)
