import random

# ------------------ Deterministic Quick Sort ------------------
def deterministic_quicksort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[-1]        # fixed pivot (last element)
    left = [x for x in arr[:-1] if x <= pivot]
    right = [x for x in arr[:-1] if x > pivot]
    return deterministic_quicksort(left) + [pivot] + deterministic_quicksort(right)


# ------------------ Randomized Quick Sort ------------------
def randomized_quicksort(arr):
    if len(arr) <= 1:
        return arr
    pivot = random.choice(arr)     # random pivot
    left = [x for x in arr if x < pivot]
    mid = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return randomized_quicksort(left) + mid + randomized_quicksort(right)


# ------------------ MAIN PROGRAM ------------------
arr = [10, 7, 8, 9, 1, 5]

print("Original Array:", arr)

print("\nDeterministic Quick Sort Output:")
print(deterministic_quicksort(arr))

print("\nRandomized Quick Sort Output:")
print(randomized_quicksort(arr))
