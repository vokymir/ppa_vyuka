
def pocet_nejcastejsich(arr:list[int]) -> int:
    """zadani: cisla jsou 1...100"""
    pocty:list[int] = [0 for _ in range(101)]
    for cislo in arr:
        pocty[cislo] += 1

    max:int = 0
    for pocet in pocty:
        if pocet > max:
            max = pocet

    return max

if __name__ == "__main__":
    arr:list[int] = [1,5,8,3,1,3,7,6,3,3]
    print(pocet_nejcastejsich(arr))