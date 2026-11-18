
def fancy_input_array(n:int) -> list[int]:
    arr:list[int] = [0 for _ in range(n)]
    line_len:int = 0 # store how the line should be long with only valid chars
    print("[", end="")
    line_len += 1
    for i in range(n):
        while True: # until good input
            inp:str = input()
            try:
                arr[i] = int(inp)
                line_len += len(inp)
                print(f"\x1b[1F\x1b[{line_len}C, ", end="") # 1 up(x=0), line_len right
                line_len += 2 # for ", "
                break
            except:
                print(f"\x1b[1F\x1b[{line_len}C\x1b[0J", end="") # 1 up, line_len right
    print("\x1b[2D]") # remove the ", "

    return arr

if __name__ == "__main__":
    fancy_input_array(5)