class persoon:
    def __init__(self, naam, leeftijd):
        self.naam = naam
        self.leeftijd = leeftijd

    def info(self):
        print(f"{self.naam}, {self.leeftijd}")

    def begroet(self):
        print(f"hoi ik ben {self.naam}")

persoon1 = persoon("Jayden", 17)
persoon1.info()
persoon1.begroet()