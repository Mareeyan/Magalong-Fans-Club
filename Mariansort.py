import random
import time

def mariansort():
    operation_count = 0  # local variable to mariansort

    def partition(arr, low, high):
        nonlocal operation_count
        pivot = arr[high]
        i = low - 1

        for j in range(low, high):
            operation_count += 1  # comparison arr[j] <= pivot
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
                operation_count += 3  # swap assignments

        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        operation_count += 3  # swap assignments
        return i + 1

    def quick_sort(arr, low, high):
        nonlocal operation_count
        if low < high:
            pi = partition(arr, low, high)
            operation_count += 1  # comparison low < high
            quick_sort(arr, low, pi - 1)
            quick_sort(arr, pi + 1, high)

    def counting_sort(arr, exp):
        nonlocal operation_count
        n = len(arr)
        output = [0] * n
        count = [0] * 10

        for i in range(n):
            index = (arr[i] // exp) % 10
            count[index] += 1
            operation_count += 3  # 1 div, 1 mod, 1 addition

        for i in range(1, 10):
            count[i] += count[i - 1]
            operation_count += 1  # addition

        i = n - 1
        while i >= 0:
            index = (arr[i] // exp) % 10
            output[count[index] - 1] = arr[i]
            count[index] -= 1
            operation_count += 4  # 1 div, 1 mod, 1 assignment, 1 decrement
            i -= 1

        for i in range(n):
            arr[i] = output[i]
            operation_count += 1  # assignment

    def radix_sort(arr):
        nonlocal operation_count
        max_num = max(arr)
        exp = 1
        while max_num // exp > 0:
            counting_sort(arr, exp)
            exp *= 10
            operation_count += 1  # each pass increment

    def hybrid_sort(arr, threshold=1000):
        if len(arr) <= threshold:
            quick_sort(arr, 0, len(arr) - 1)
        else:
            radix_sort(arr)

    # Generate dataset
    random.seed(42)
    arr = [random.randint(1, 100) for _ in range(300)]

    # Reset operation count before sorting
    operation_count = 0

    # Measure time
    start_time = time.time()
    hybrid_sort(arr)
    end_time = time.time()

    print(f"Sorted array (first 20 elements): {arr[:20]}")
    print(f"Time taken: {(end_time - start_time)*1000:.4f} ms")
    print(f"Total basic operations counted: {operation_count}")

    return end_time - start_time

# Run 10 times and compute average time
total_time = 0
for i in range(10):
    print(f"Run {i+1}:")
    t = mariansort()
    total_time += t
    print("-------------------")

average_time_ms = (total_time / 10) * 1000
print(f"Average time over 10 runs: {average_time_ms:.4f} ms")
