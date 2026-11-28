s = input("Введите строку S: ")
t = input("Введите строку T: ")
prefix = [0] * len(t)
j = 0
for i in range(1, len(t)):
    while j and t[i] != t[j]:
        j = prefix[j - 1]
    if t[i] == t[j]:
        j += 1
    prefix[i] = j

result = []
j = 0
for i, c in enumerate(s):
    while j and c != t[j]:
        j = prefix[j - 1]
    if c == t[j]:
        j += 1
    if j == len(t):
        result.append(i - len(t) + 1)
        j = prefix[j - 1]
print(*result)
