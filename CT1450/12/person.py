class Person:
    def __init__(self, bad_line:str) -> None:
        tokens:list[str] = bad_line.split()
        self.name:str = tokens[0].capitalize()
        self.surname:str = tokens[1].upper()

        self.__process_id(tokens[2])

    def __process_id(self, id:str) -> None:
        self.day:int = int(id[4:6])

        self.month:int = int(id[2:4])
        self.sex:str = "M"
        if self.month > 50:
            self.sex = "F"
            self.month -= 50
        if self.month > 20:
            self.month -= 20

        self.year:int = 1900 + int(id[0:2])
        if self.year < 1954 and len(id) > 10:
            self.year += 100

    def __str__(self) -> str:
        return f"{self.surname} {self.name} {self.day}. {self.month}. {self.year} [{self.sex}]"
    