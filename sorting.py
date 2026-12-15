def bubble_sort(arr):
    n=len(arr)
    for i in range(n):
        for j in range(0,n-i-1):
            yield ((j,j+1), "compare")
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
                yield ((j,j+1), "swap")

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            yield ((j,j+1),"compare")
            arr[j+ 1]=arr[j]
            j-=1
            yield ((max(0,j),j+1),"shift")
        if j >= 0:
            yield ((j, j + 1),"compare")
        arr[j + 1] = key
        yield ((j + 1, i),"insert")

def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
            yield ((min_idx, j), "compare")
        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
            yield ((i, min_idx), "swap")

def merge(arr, left, mid, right):
    n1 = mid - left + 1
    n2 = right - mid
    L = arr[left:left + n1]
    R = arr[mid + 1:mid + 1 + n2]
    i = j = 0
    k = left

    while i < n1 and j < n2:
        if L[i] <= R[j]:
            arr[k] = L[i]
            i += 1
        else:
            arr[k] = R[j]
            j += 1
        yield ((k, k), "merge")
        k += 1

    while i < n1:
        arr[k] = L[i]
        yield ((k, k), "merge")
        i += 1
        k += 1

    while j < n2:
        arr[k] = R[j]
        yield ((k, k), "merge")
        j += 1
        k += 1

def merge_sort(arr, left=0, right=None):
    if right is None:
        right = len(arr) - 1
    if left >= right:
        return
    mid = (left + right) // 2
    yield from merge_sort(arr, left, mid)
    yield from merge_sort(arr, mid + 1, right)
    yield from merge(arr, left, mid, right)

def partition(arr, low, high):
    mid = (low + high) // 2
    pivot = arr[mid]
    left = []
    right = []

    for i in range(low, high + 1):
        if i == mid:
            continue
        yield ((i, mid, mid), "compare")
        if arr[i] < pivot:
            left.append(arr[i])
        else:
            right.append(arr[i])

    pivot_index = low + len(left)
    combined = left + [pivot] + right

    for offset, val in enumerate(combined):
        target = low + offset
        arr[target] = val
        yield ((target, pivot_index, pivot_index), "overwrite")

    return pivot_index

def quick_sort(arr, low=0, high=None):
    if high is None:
        high = len(arr) - 1
    if low >= high:
        return
    pivot_index = yield from partition(arr, low, high)
    yield from quick_sort(arr, low, pivot_index - 1)
    yield from quick_sort(arr, pivot_index + 1, high)
