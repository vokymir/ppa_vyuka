from math import inf
import random as r

def input_array(n:int) -> list[int]:
    arr:list[int] = [0 for _ in range(n)]

    for i in range(n):
        while True:
            try:
                arr[i] = int(input())
                break
            except:
                print("toto neni cislo")

    return arr

def generate_range(n:int, first:int, step:int) -> list[int]:
    """
    vygeneruje pole zadané délky, naplněné hodnotami od first s krokem step
    """
    arr:list[int] = [0 for _ in range(n)]
    for i in range(n):
        arr[i] = first + i * step
    return arr

def generate_random_array(n:int, min:int, max:int) -> list[int]:
    """
    vygeneruje pole zadané délky naplněné náhodnými čísly z intervalu <min, max>
    """
    # return [r.randint(min, max) for _ in range(n)]

    arr:list[int] = [0 for _ in range(n)]
    for i in range(n):
        arr[i] = r.randint(min, max)
    return arr

def array_min(array:list[int]) -> int:
    curr_min:int = inf
    for prvek in array:
        if prvek < curr_min:
            curr_min = prvek
    return curr_min

def array_max(array:list[int]) -> int:
    curr_max:int = -inf
    for prvek in array:
        if prvek > curr_max:
            curr_max = prvek
    return curr_max

def array_sum(array:list[int]) -> int:
    sum:int = 0
    for prvek in array:
        sum += prvek
    return sum

def array_avg(array:list[int]) -> float:
    sum:int = array_sum(array)
    return sum / len(array)

def chart_line(array:list[int]) -> None:
    for elem in array:
        print(f"{elem}\t {"█" * elem}")

def chart_bar(array:list[int]) -> None:
    maximum:int = array_max(array)
    for i in range(maximum, 0, -1):
        for j in range(len(array)):
            if array[j] >= i:
                print("█", end="")
            else:
                print(" ", end="")
        print("")

    for i in range(len(array)):
        print(f"{array[i]}", end="")
    print("")
    
def histogram(data:list[int]) -> list[int]:
    hist:list[int] = [0 for _ in range(array_max(data) + 1)]
    for num in data:
        hist[num] += 1
    return hist

if __name__ == "__main__":
    x:list[int] = generate_random_array(10, 0, 5)
    h:list[int] = histogram(x)
    print(x)
    chart_bar(h)

