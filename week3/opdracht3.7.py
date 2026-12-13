#leeftijd = int(input("wat is uw leeftijd? "))
#if leeftijd < 18: print("Je mag dit product niet kopen")
#else:
#    idcheck = str(input("heeft uw een geldig id? "))
#    if idcheck == "ja":
#        print("Je mag dit product kopen")
#    else:
#        print("kom terug met een geldig id")

leeftijd = int(input("wat is uw leeftijd? "))
idcheck = str(input("heeft uw een geldig id, ja of nee? "))
if leeftijd >= 18 and idcheck == "ja":
    print("Je mag dit product halen")
else: print("Je mag dit product niet halen")