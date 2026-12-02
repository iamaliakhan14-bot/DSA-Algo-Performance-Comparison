
def bubble_sort(arr):
    n = len(arr)

    for i in range(n):
        for j in range(0, n - i - 1):

            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr


# Testing Bubble Sort
numbers = [45, 12, 89, 3, 27, 10]

print("Original List:", numbers)

result = bubble_sort(numbers.copy())

print("Sorted List:", result)

def selection_sort(arr):
    n = len(arr)

    for i in range(n):
        min_index = i

        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr


# Testing Selection Sort
numbers = [45, 12, 89, 3, 27, 10]

print("\nSelection Sort:")
print("Original List:", numbers)

result = selection_sort(numbers.copy())

print("Sorted List:", result)

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr


# Testing Insertion Sort
numbers = [45, 12, 89, 3, 27, 10]

print("\nInsertion Sort:")
print("Original List:", numbers)

result = insertion_sort(numbers.copy())

print("Sorted List:", result)

def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]

    return i + 1


def quick_sort(arr, low, high):
    if low < high:
        pivot_index = partition(arr, low, high)

        quick_sort(arr, low, pivot_index - 1)
        quick_sort(arr, pivot_index + 1, high)

    return arr


# Testing Quick Sort
numbers = [45, 12, 89, 3, 27, 10]

print("\nQuick Sort:")
print("Original List:", numbers)

result = quick_sort(numbers.copy(), 0, len(numbers) - 1)

print("Sorted List:", result)

def heapify(arr, n, i):
    largest = i

    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and arr[left] > arr[largest]:
        largest = left

    if right < n and arr[right] > arr[largest]:
        largest = right

    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]

        heapify(arr, n, largest)


def heap_sort(arr):
    n = len(arr)

    # Build Max Heap
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)

    # Extract elements one by one
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]

        heapify(arr, i, 0)

    return arr


# Testing Heap Sort
numbers = [45, 12, 89, 3, 27, 10]

print("\nHeap Sort:")
print("Original List:", numbers)

result = heap_sort(numbers.copy())

print("Sorted List:", result)

import time

def compare_algorithms(numbers):

    algorithms = {
        "Bubble Sort": bubble_sort,
        "Selection Sort": selection_sort,
        "Insertion Sort": insertion_sort,
        "Quick Sort": lambda arr: quick_sort(arr, 0, len(arr) - 1),
        "Heap Sort": heap_sort
    }

    print("\n--- PERFORMANCE COMPARISON ---")
    print("Number of elements:", len(numbers))
    print("-" * 45)

    for name, algorithm in algorithms.items():

        arr = numbers.copy()

        start_time = time.perf_counter()

        algorithm(arr)
        print("Sorted list:", arr)

        end_time = time.perf_counter()

        execution_time = end_time - start_time

        print(name, ":", round(execution_time, 8), "seconds")

        if arr != sorted(numbers):
            print("Error: Incorrect sorting result!")


# Testing Performance Comparison

numbers = [45, 12, 89, 3, 27, 10, 56, 8, 34, 1]

compare_algorithms(numbers)

import random

while True:
    print("\n===== DSA ALGORITHM PERFORMANCE SYSTEM =====")
    print("1. Enter numbers manually")
    print("2. Generate random numbers")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        try:
            user_input = input("Enter numbers separated by spaces: ")
            numbers = list(map(int, user_input.split()))

            if not numbers:
                print("Please enter at least one number.")
                continue

            compare_algorithms(numbers)

        except ValueError:
            print("Invalid input! Please enter integers only.")

    elif choice == "2":
        try:
            size = int(input("Enter number of elements: "))

            if size <= 0:
                print("Size must be greater than zero.")
                continue

            numbers = [random.randint(1, 10000) for _ in range(size)]

            print("Generated numbers:", numbers)
            compare_algorithms(numbers)

        except ValueError:
            print("Please enter a valid number.")

    elif choice == "3":
        print("Thank you for using the system!")
        break

    else:
        print("Invalid choice! Please try again.")
