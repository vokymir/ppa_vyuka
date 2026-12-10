from person import Person

if __name__ == "__main__":
    people:list[Person] = []

    line:str = input()
    while line != "":
        p:Person = Person(line)
        people.append(p)
        line = input()

    for p in people:
        print(p)
