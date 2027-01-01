try:
    print("voer twee getallen in")
    getal1 = int(input())
    getal2 = int(input())
    print(getal1 / getal2)
except ZeroDivisionError: print("kan niet")