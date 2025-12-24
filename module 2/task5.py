talents = float(input("Enter talents: \n"))
pounds = float(input("Enter pounds: \n"))
lots = float(input("Enter lots: \n"))

LOTS_IN_POUND = 32
POUNDS_IN_TALENT = 20
GRAMS_IN_LOT = 13.3

grams_from_talents = talents * POUNDS_IN_TALENT * LOTS_IN_POUND * GRAMS_IN_LOT
grams_from_pounds = pounds * LOTS_IN_POUND * GRAMS_IN_LOT
grams_from_lots = lots * GRAMS_IN_LOT

total_grams = grams_from_talents + grams_from_pounds + grams_from_lots

kilograms = int(total_grams // 1000)
grams = total_grams % 1000

print("\nThe weight in modern units: ")
print(f"{kilograms} kilograms and {grams:.2f} grams.")