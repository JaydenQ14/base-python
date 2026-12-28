class persoon:
    def __init__(self, naam):
        self.naam = naam

    def begroet(self):
        print(f"{self.naam}")

p1 = persoon("Jayden")