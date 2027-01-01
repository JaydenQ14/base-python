try:
    print("geef twee getallen")
    getal1 = float(input())
    getal2 = float(input())
    print(f"{getal1} + {getal2} = {getal1 + getal2}")
    print(f"{getal1} - {getal2} = {getal1 - getal2}")
    print(f"{getal1} * {getal2} = {getal1 * getal2}")
    print(f"{getal1} / {getal2} = {getal1 / getal2}")
except ValueError: print("dit is geen geldig getal")
except ZeroDivisionError: print("kan niet")
finally:
    print("klaar met rekenen!")