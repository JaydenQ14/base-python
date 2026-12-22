class persoon:
    def __init__(self, naam, leeftijd):
        self.naam = naam
        self.leeftijd = leeftijd

    def info(self):
        print(f"{self.naam}, {self.leeftijd}")

    def begroet(self):
        print(f"hoi ik ben {self.naam}")

persoon1 = persoon("Justin", 17)
persoon2 = persoon("Matthew", 9)
persoon3 = persoon("Thishan", 182)
persoon1.info()
persoon1.begroet()
persoon2.begroet()
persoon3.begroet()