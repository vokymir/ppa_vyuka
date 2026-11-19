import random as r
import math

# načte z klávesnice pole zadané délky a vrátí jej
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
    arr:list[int] = [0 for _ in range(n)]
    for i in range(n):
        arr[i] = r.randint(min, max)
    return arr

def array_min(array:list[int]) -> int:
    nejvetsi:int = math.inf 
    for prvek in array:
        if prvek < nejvetsi:
            nejvetsi = prvek
    return nejvetsi

def array_max(array:list[int]) -> int:
    nejmensi:int = -math.inf
    for prvek in array:
        if prvek > nejmensi:
            nejmensi = prvek
    return nejmensi

def array_sum(array:list[int]) -> int:
    sum:int = 0
    for prvek in array:
        sum += prvek
    return sum

def array_avg(array:list[int]) -> float:
    sum:int = array_sum(array)
    return sum / len(array)

def chart_line(array:list[int]) -> None:
    for i in range(len(array)):
        print(f"{array[i]} [{i}]\t{"█" * array[i]}")

def chart_bar(array:list[int]) -> None:
    nejvetsi:int = array_max(array)
    for i in range(nejvetsi, 0, -1):
        for prvek in array:
            if prvek >= i:
                print("█", end="")
            else:
                print(" ", end="")
        print()
    for prvek in array:
        print(prvek, end="")
    print()

def histogram(data:list[int]) -> list[int]:
    nejvetsi:int = array_max(data)
    hist:list[int] = [0 for _ in range(nejvetsi + 1)]
    for prvek in data:
        hist[prvek] += 1
    return hist

if __name__ == "__main__":
    # r.seed()
    arr:list[int] = generate_random_array(10,0,5)
    print(arr)
    chart_line(histogram(arr))