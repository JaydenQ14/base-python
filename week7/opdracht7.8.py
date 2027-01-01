try:
    getal = int(input("Geef een getal: "))
except ValueError:
    print("Ongeldig getal")
    print(getal)

#ik denk dat het na 'Ongeldig getal' niks meer print en een error geeft
#omdat het de 0 in hell0 niet gaat zien als getal maar als tekst