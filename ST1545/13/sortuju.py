from prepare import *

def bubble_sort(arr:list[int]):
    for i in range(len(arr) - 1):
        for j in range(len(arr) - i - 1):
            if arr[j] > arr[j+1]:
                tmp:int = arr[j]
                arr[j] = arr[j+1]
                arr[j+1] = tmp


arr:list[int] = generateRandomArray(5, 0, 10, 42)
orig:list[int] = arr.copy()
print(arr)
bubble_sort(arr)
print(arr)
testIsSorted(arr)
testContainsSame(arr, orig)