s = input("Введите скобочную последовательность: ")
balance = 0
removed = 0
for c in s:
    if c == '(':
        balance += 1
    elif balance > 0:
        balance -= 1
    else:
        removed += 1
print(removed + balance)
