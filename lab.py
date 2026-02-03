import random

def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)

def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

def bubble_sort(arr):
    n = len(arr)
    arr = arr.copy()  
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr

array = [random.randint(1, 100) for _ in range(100)]

print("Исходный массив:", array[:10])

quick_result = quick_sort(array)
merge_result = merge_sort(array)
bubble_result = bubble_sort(array)

print("Быстрая сортировка:", quick_result[:10])
print("Сортировка слиянием:", merge_result[:10])
print("Пузырьковая сортировка:", bubble_result[:10])
print(
      quick_result == merge_result == bubble_result)