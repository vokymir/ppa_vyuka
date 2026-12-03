
class Human:
    def __init__(self, name:str, age:int, height:float, weigth:float):
        self.__name = name
        self.__age = age
        self.__height = height
        self.__weigth = weigth

    def __str__(self) -> str:
        return f"{self.__name} ({self.__weigth})"

    def greet(self) -> None:
        print(f"Hola, yo soy {self.__name}.")

    @property
    def age(self) -> int:
        return self.__age

    @property
    def weigth(self) -> float:
        return self.__weigth

    @weigth.setter
    def weigth(self, w:float) -> None:
        if w < 20 or w > 300:
            print("nenenenene")
            return
        self.__weigth = w


kuba:Human = Human("kuba", 50, 200, 150)
kuba.weigth = -19
print(kuba.weigth)

def A(h:Human) -> Human:
    a:Human = Human("Jarda", 45, 160, 77)
    return a

c:Human = A(kuba)
print(c)