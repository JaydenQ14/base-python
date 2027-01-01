try:
    print("voer twee getallen in")
    getal1 = float(input())
    getal2 = float(input())
    print(getal1 / getal2)
except ZeroDivisionError: print("kan niet")