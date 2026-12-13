prijs = int(input("Wat is de prijs?: €"))
leden = str(input("ben je lid? ja of nee?: "))
if leden == "ja":
    print(f"de prijs is €{prijs * 0.9}")
else: print(f"de prijs is €{prijs}")