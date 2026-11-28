n, m = map(int, input("Введите количество площадок N и дорог M: ").split())
d = [[float('inf')] * n for _ in range(n)]
for i in range(n):
    d[i][i] = 0
for i in range(m):
    u, v, w = map(int, input(f"Введите дорогу {i + 1} (U V W): ").split())
    u -= 1
    v -= 1
    d[u][v] = d[v][u] = min(d[u][v], w)

for k in range(n):
    for i in range(n):
        for j in range(n):
            d[i][j] = min(d[i][j], d[i][k] + d[k][j])

print(min(range(n), key=lambda i: max(d[i])) + 1)
