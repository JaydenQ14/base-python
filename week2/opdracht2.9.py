#leeftijd = input("Wat is je leeftijd? ")
#volgend_jaar = leeftijd + 1
#print(volgend_jaar)
#dit werkt niet omdat het getal wat je invoert als string ingevoerd wordt
#en je kan niet rekenen met een string, dus moet je het eerst omzetten in een int

#dit is de gefixde versie:
leeftijd = int(input("Wat is je leeftijd? "))
volgend_jaar = leeftijd + 1
print(volgend_jaar)