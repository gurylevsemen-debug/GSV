s = input("Введите строку S: ")
t = input("Введите строку T: ")
if len(s) != len(t):
    print(-1)
elif s == t:
    print(0)
else:
    pos = (s + s).rfind(t, 0, 2 * len(s) - 1)
    print(len(s) - pos if pos != -1 else -1)
