
# Task 1

def shaker_sort(arr):
    
    n = len(arr) - 1
    x = 0
    
    while True:
        
        sorting = False
        
        for i in range(x, n):
            if arr[i] > arr[i+1]:
                sorting = True
                arr[i], arr[i+1] = arr[i+1], arr[i]
        n = n - 1

        for j in range(n, x, -1):
            if arr[j] < arr[j-1]:
                sorting = True
                arr[j], arr[j-1] = arr[j-1], arr[j]
        x = x + 1
        
        if not sorting:
            return arr
    

arr = [3, 45, 5, 8, 11, 1, 22, 44, 43, 6, 105]            
print(shaker_sort(arr))

"""
    It may be appropriate when the list is small or nearly sorted, especially when small elements ("turtles") are located near the end of the list. Unlike standard bubble sort, which moves trailing small elements only one position per pass, bidirectional bubble sort moves them to the beginning in a single backward pass, significantly reducing the number of iterations.
"""

# Task 2

arr = [3, 45, 5, 8, 11, 1, 22, 44, 43, 6, 105]

print(arr)

def merge(arr, left, mid, right):
    
    l = []
    for i in range(left, mid + 1):
        l.append(arr[i])
        
    r = []
    for j in range(mid + 1, right + 1):
        r.append(arr[j])
        
    i = 0
    j = 0
    k = left
    
    while i < len(l) and j < len(r):
        if l[i] <= r[j]:
            arr[k] = l[i]
            i += 1
        else:
            arr[k] = r[j]
            j += 1
        k += 1
        
    while i < len(l):
        arr[k] = l[i]
        i += 1
        k += 1
        
    while j < len(r):
        arr[k] = r[j]
        j += 1
        k += 1


def merge_sort(arr, left, right):
    
    if left >= right:
        return
    
    mid = (left + right) // 2
    
    merge_sort(arr, left, mid)
    merge_sort(arr, mid + 1, right)
    
    merge(arr, left, mid, right)
    
merge_sort(arr, 0, len(arr)-1)
print(arr)

# Task 3

"""
Task 3 Analysis & Answers

1. Why does this make sense?
Quicksort relies on recursion, which introduces significant overhead (function call 
stack management) when dealing with very small sublists. On the other hand, Insertion 
sort is an iterative, low-overhead algorithm that performs extremely fast on small 
arrays (typically under 10–20 elements). By combining both approaches, we get the best 
of both worlds: Quicksort efficiently divides the large list into small chunks, and 
Insertion sort quickly finishes sorting those small partitions without wasting 
resources on deep recursion.

3. Analysis Conclusion:
When limit = 1 (pure Quicksort), execution takes longer due to the excessive recursive 
calls on tiny subarrays. Increasing the partition limit to 10–30 elements noticeably 
reduces execution time and yields the best performance. However, pushing the limit too 
high (50, 100, and above) degrades performance again, because Insertion sort has a 
time complexity of O(n^2) and becomes inefficient on larger sublists.
"""

import random
import time

def insertion_sort(arr, low, high):
  for i in range(low + 1, high + 1):
    key = arr[i]
    j = i - 1
    while j >= low and arr[j] > key:
      arr[j + 1] = arr[j]
      j -= 1
    arr[j + 1] = key

def partition(arr, low, high):
  pivot = arr[high]
  i = low - 1
  for j in range(low, high):
    if arr[j] <= pivot:
      i += 1
      arr[i], arr[j] = arr[j], arr[i]
  arr[i + 1], arr[high] = arr[high], arr[i + 1]
  return i + 1


def hybrid_quicksort(arr, low, high, limit):
  while low < high:
    
    if high - low + 1 <= limit:
      insertion_sort(arr, low, high)
      break
    else:
      pivot_index = partition(arr, low, high)

      if pivot_index - low < high - pivot_index:
        hybrid_quicksort(arr, low, pivot_index - 1, limit)
        low = pivot_index + 1
      else:
        hybrid_quicksort(arr, pivot_index + 1, high, limit)
        high = pivot_index - 1


if __name__ == "__main__":
  LIST_SIZE = 50000
  base_list = [random.randint(0, 100000) for _ in range(LIST_SIZE)]

  limits_to_test = [1, 5, 10, 15, 20, 30, 50, 100]

  print(f"Benchmarking sorting on a random list of {LIST_SIZE} integers:\n")

  for limit in limits_to_test:
    
    test_list = base_list.copy()

    start_time = time.perf_counter()
    hybrid_quicksort(test_list, 0, len(test_list) - 1, limit)
    end_time = time.perf_counter()

    
    assert test_list == sorted(base_list), "Sorting failed!"

    elapsed_time = (end_time - start_time) * 1000
    print(f"Partition Limit = {limit:3d} | Time: {elapsed_time:.2f} ms")
