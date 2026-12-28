class Klant:
    def __init__(self, klant_id, naam, tnum):
        self.klant_id = klant_id
        self.naam = naam
        self.tnum = tnum

    def __str__(self):
        return f"{self.klant_id}, {self.naam}, {self.tnum}"

klanten = [
    Klant(1, "Jayden", "0637183473"),
    Klant(2, "Justin", "061192834"),
    Klant(3, "Matthew", "068910234"),
    Klant(4, "Thishan", "0600272633"),
    Klant(5, "Bhishan", "06993744502"),
]

for klant in klanten:
    if len(klant.tnum) >= 10:  print(klant)
    else: print(f"{klant} let op: het telefoonnummer is ongeldig")

