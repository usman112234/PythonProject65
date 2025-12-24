largest = None
smallest = None

while True:

    number = input("Enter a number: ")

    if number != "":
        number = int(number)

        if smallest is None or number < smallest:
            smallest = number
        if largest is None or number > largest:
            largest = number
    else:
        break
print("The smallest number is: ", smallest)
print("The largest number is: ", largest)