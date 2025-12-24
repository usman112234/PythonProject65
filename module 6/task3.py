airports={}

while True:
    print("Choose an option: ")
    print("1. Enter a new airport")
    print("2. Fetch information of an existing airport")
    print("3. Quit the program")

    number = input("Enter your number (1, 2, 3): ")

    if number == "1":
        icao = input("Enter ICAO code: ").upper()
        name = input("Enter airport name: ")
        airports[icao] = name
        print("Airport saved!")
    elif number == "2":
        icao = input("Enter ICAO code to fetch: ").upper()
        if icao in airports:
            print(airports[icao])
        else:
            print("Airport not found.")
    elif number == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid option. Please enter 1, 2, or 3.")