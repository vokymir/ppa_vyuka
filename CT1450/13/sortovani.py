from priprava import *

def insert_sort(arr:list[int]):
    for i in range(1, len(arr)):
        val:int = arr[i]
        idx:int = i-1
        while idx >= 0 and val < arr[idx]:
            arr[idx+1] = arr[idx]
            idx -= 1
        arr[idx+1] = val


arr:list[int] = generate_random_array(10, 0, 10, 42)
orig:list[int] = arr.copy()
insert_sort(arr)
test_is_sorted(arr)
test_contains_same(orig, arr)

print(f"orig: {orig}")
print(f"sort: {arr}")