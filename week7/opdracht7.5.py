try:
    print("voer getallen in")
    getal = float(input())
    while getal != int:
        getal = float(input())

except ValueError: print("Ongeldige invoer")