class Item:
    """
    Item
+str name [Read]
+float pricePerUnit [Read]
+int units [Read/Write]
+float priceTotal [Read]
+__init__(name:str, pricePerUnit:float, units:int)
+__str__() : str
    """
    def __init__(self, name:str, ppu:float, u:int):
        self.__name = name
        self.__ppu = ppu
        self.__u = u

    def __str__(self) -> str:
        """
rohlik    5 Kc    2 ks    10 Kc
        """
        return f"{self.__name}\t{self.__ppu} Kc\t{self.__u} ks\t{self.priceTotal}"

    @property
    def priceTotal(self) -> float:
        return self.__ppu * self.__u

    @property
    def name(self) -> str:
        return self.__name

    @property
    def pricePerUnit(self) -> float:
        return self.__ppu

    @property
    def units(self) -> int:
        return self.__u

    @units.setter
    def units(self, u:int) -> None:
        self.__u = u