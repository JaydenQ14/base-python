jaartal = int(input("Voer een jaartal in: "))
if (jaartal % 4 == 0 and jaartal % 100 != 0) or (jaartal % 400 == 0):
    print(f"{jaartal} is een schikkeljaar")
else: print(f"{jaartal} is geen een schikkeljaar")
