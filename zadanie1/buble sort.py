def bubble_sort_optimized(arr):
    n = len(arr)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr

# Правильный вызов
numbers = [64, 34, 25, 12, 22, 11, 90]
sorted_numbers = bubble_sort_optimized(numbers)
print("Отсортированный список:", sorted_numbers)
