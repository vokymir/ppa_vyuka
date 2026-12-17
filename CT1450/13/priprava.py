import random as r

def generate_random_array(n:int, minval:int, maxval:int, seed:int|None = None) -> list[int]:
    arr:list[int] = [0] * n
    rnd = r.Random()
    rnd.seed(seed)
    for i in range(len(arr)):
        arr[i] = rnd.randint(minval, maxval)
    return arr

def test_is_sorted(arr:list[int]):
    for i in range(len(arr) - 1):
        assert arr[i+1] >= arr[i], "array is not sorted"

def test_contains_same(arr1:list[int], arr2:list[int]):
    assert len(arr1) == len(arr2), "arr lengths differ"
    for i in range(len(arr1)):
        count:int = 0
        for j in range(len(arr1)):
            if arr1[j] == arr1[i]:
                count += 1
        other_count:int = 0
        for j in range(len(arr2)):
            if arr2[j] == arr1[i]:
                other_count += 1
        assert count == other_count, "arrays doesn't contain same vals"