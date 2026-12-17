import random as r

def generateRandomArray(n:int, min:int, max:int, seed: int|None = None) -> list[int]:
    arr:list[int] = [0 for _ in range(n)]
    rnd = r.Random(seed)
    for i in range(len(arr)):
        arr[i] = rnd.randint(min, max)
    return arr

def testIsSorted(data:list[int]):
    for i in range(len(data) - 1):
        assert data[i] <= data[i+1], "neni to serazeny"

def testContainsSame(data1:list[int], data2:list[int]):
    assert len(data1) == len(data2), "ruzne dlouhy??? to si delas srandu"
    for i in range(len(data1)):
        count:int = 0
        for j in range(len(data1)):
            if data1[i] == data1[j]:
                count += 1
        other_count:int = 0
        for j in range(len(data2)):
            if data1[i] == data1[j]:
                other_count += 1
        assert count == other_count, "nekde se nam neco ztratilo"


