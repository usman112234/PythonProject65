seasons = ("spring","summer","autumn","winter")

month = int(input("Enter the month(1 to 12): "))

if month == 12 or 0 < month < 3:
    print(seasons[3])
elif month >= 3 and month < 6:
    print(seasons[0])
elif month >= 6 and month < 9:
    print(seasons[1])
elif month >= 9 and month < 12:
    print(seasons[2])
else:
    print("You have to input 1-12 value.")