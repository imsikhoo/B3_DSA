import matplotlib.pyplot as plt
from NumRng import nums

    
def quick_sort(arr, lo = 0, hi = None):
    if hi is None:
        hi = len(arr) - 1
    if lo >= hi:
        return

    pivot = arr[hi]
    i = lo - 1
    for j in range(lo, hi):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[hi] = arr[hi], arr[i + 1]
    k = i + 1

    quick_sort(arr, lo, k - 1)
    quick_sort(arr, k + 1, hi)

quick_sort(nums)

print(*nums)
plt.figure()
plt.bar(range(1000), nums)
plt.title("After Sorting")
plt.xlabel("Index")
plt.ylabel("Value")
plt.show()