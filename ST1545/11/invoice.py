
class Item:
    def __init__(self, name:str, pricePerUnit:float, units:int) -> None:
        self.__name = name
        self.__pricePerUnit = pricePerUnit
        self.__units = units

    def __str__(self) -> str:
        """rohlik    5 Kc    2 ks    10 Kc"""
        return f"{self.__name}\t{self.__pricePerUnit} Kc\t{self.__units} ks\t{self.priceTotal}"

    @property
    def priceTotal(self) -> float:
        return self.__pricePerUnit * self.__units

    @property
    def name(self) -> str:
        return self.__name

    @property
    def pricePerUnit(self) -> float:
        return self.__pricePerUnit

    @property
    def units(self) -> int:
        return self.__units

    @units.setter
    def units(self, u:int) -> None:
        if u < 0:
            print("nenenenene")
            return
        self.__units = u