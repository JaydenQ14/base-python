lengte = float(input("voer uw lengte in in meters: "))
gewicht = float(input("voer uw gewicht in in kilos: "))
bmi = gewicht / (lengte * lengte)

if bmi < 18.5: print(f"uw BMI is {bmi}, uw bent ondergewicht")
elif bmi > 30: print(f"uw BMI is {bmi}, uw bent overgewicht")
else: print(f"uw BMI is {bmi}, u heeft een gezond gewicht")