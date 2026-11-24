import timeit

# binary search

arr = [1, 3, 5, 6, 8, 11, 22, 43, 44, 45, 105]


def bin_search(arr: list, target, low=0, high=None):

    if high is None:
        high = len(arr) - 1

    if low > high:
        return -1

    mid = (high + low) // 2

    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        low = mid + 1
    else:
        high = mid - 1

    return bin_search(arr, target, low, high)

print(bin_search(arr, 8))


# Fibonacci search

def fib(n):

    fib_m1 = 1
    fib_m2 = 0
    fib_m = 0

    while fib_m < n:

        fib_m = fib_m1 + fib_m2

        if fib_m >= n:
            return fib_m, fib_m2, fib_m1

        fib_m2 = fib_m1
        fib_m1 = fib_m


def fibonacci_search(arr, target):

    offset = -1
    n = len(arr)

    if n == 0:
        return -1

    fib_m, fib_m2, fib_m1 = fib(n)

    while fib_m > 1:

        i = min(offset + fib_m2, n - 1)

        if arr[i] < target:
            offset = i
            fib_m = fib_m1
            fib_m1 = fib_m2
            fib_m2 = fib_m - fib_m1
        elif arr[i] > target:
            fib_m = fib_m2
            fib_m1 = fib_m1 - fib_m2
            fib_m2 = fib_m - fib_m1
        else:
            return i

    if fib_m1 and offset + 1 < n and arr[offset + 1] == target:
        return offset + 1

    return -1


print(fibonacci_search(arr, 43))

# Execution time benchmark (timeit)

big_arr = list(range(1_000_000))
target = 999_999

time_binary = timeit.timeit(lambda: bin_search(big_arr, target), number=10000)
time_fib = timeit.timeit(lambda: fibonacci_search(big_arr, target), number=10000)

print(f"\nBinary Search (10,000 runs): {time_binary:.5f} sec") #Binary Search (10,000 runs): 0.04141 sec
print(f"Fibonacci Search (10,000 runs): {time_fib:.5f} sec") #Fibonacci Search (10,000 runs): 0.02411 sec
