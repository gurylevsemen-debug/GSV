import heapq

n, m, k, c = map(int, input("Введите N, M, K и C через пробел: ").split())
cities = list(map(int, input("Введите номера городов через пробел: ").split()))
graph = [[] for _ in range(n + 1)]
for i in range(m):
    u, v, t = map(int, input(f"Введите дорогу {i + 1} (U V T): ").split())
    graph[u].append((v, t))
    graph[v].append((u, t))

dist = [float('inf')] * (n + 1)
dist[c] = 0
queue = [(0, c)]
while queue:
    d, u = heapq.heappop(queue)
    if d != dist[u]:
        continue
    for v, t in graph[u]:
        if d + t < dist[v]:
            dist[v] = d + t
            heapq.heappush(queue, (dist[v], v))

for city in sorted(cities, key=lambda x: (dist[x], x)):
    print(city, dist[city])
