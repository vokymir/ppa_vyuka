import random as r

class Human:
    def __init__(self, name:str, height:float, weight:float) -> None:
        self.__name:str = name
        self.__height:float = height
        self.__weight:float = weight

    @property
    def height(self) -> float:
        return self.__height

    @height.setter
    def height(self, h:float) -> None:
        if h < 30 or h > 300:
            print("nenene")
            return
        self.__height = h

    def __str__(self) -> str:
        return f"{self.__name}:\t{self.__height:.2f}\t{self.__weight:.2f}\t{self.BMI:.2f}"

    @property
    def BMI(self) -> float:
        """Only work for metric, weight in kg & height in cm."""
        return self.__weight / (self.__height ** 2) * 10_000

    def greet(self) -> None:
        print(f"Hola, yo soy {self.__name}")



def main():
    lidi:list[Human] = []
    for i in range(10):
        height:float = 100 + r.random() * 100
        weigth:float = 50 + r.random() * 50
        h:Human = Human(f"Ivan {i+1}.", height, weigth)
        lidi.append(h)

    for human in lidi:
        print(human)

if __name__ == "__main__":
    main()