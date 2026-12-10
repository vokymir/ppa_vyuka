class Person:
    def __init__(self, bad_input:str) -> None:
        better_input:str = bad_input.replace("\t"," ")
        tokens:list[str] = better_input.split()
        self.__name:str = tokens[0].capitalize()
        self.__surname:str = tokens[1].upper()

        self.__year:int
        self.__month:int
        self.__day:int
        self.__sex:str
        self.__process_id(tokens[2])

    def __process_id(self, id:str) -> None:
        # id: YYMMDD/ABC(D)
        self.__day = int(id[4:6])

        self.__month = int(id[2:4])
        self.__sex = "M"
        if self.__month > 50:
            self.__sex = "F"
            self.__month -= 50

        self.__year = 1900 + int(id[0:2])

        # 1954 change
        if self.__year < 1954 and len(id) > 10:
            self.__year += 100

        # 2004 change
        if self.__month > 20:
            self.__month -= 20

    def __str__(self) -> str:
        return f"{self.__surname} {self.__name} {self.__day}. {self.__month}. {self.__year} [{self.__sex}]"






    def __process_id2(self, id:str) -> None:
        self.__day = int(id[4:6])

        self.__sex = "M"
        self.__month = int(id[2:4])
        if self.__month > 50:
            self.__month -= 50
            self.__sex = "F"

        self.__year = 1900 + int(id[0:2])

        # change in 1954: Y2K
        if len(id) > 10 and self.__year < 1954:
            self.__year += 100

        # change in 2004: randomly month+20  