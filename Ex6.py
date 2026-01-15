talents = float(input("Enter a mass in talents here: "))
pounds = float(input("Enter a mass in pounds here: "))
lots = float(input("Enter a mass lots here: "))

total_grams = (talents * 20 * 32 * 13.3) + (pounds * 32 * 13.3) + (lots * 13.3)
kilograms = int(total_grams // 1000)
grams = total_grams % 1000
print("The weight in modern units:")
print(round(kilograms), "kilograms and", round(grams, 2), "grams.")
