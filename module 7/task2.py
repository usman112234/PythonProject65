def convertor(value):
    liter = 3.78541
    return value * liter

while True:
    quantityGasoline = int(input("Give me the quantity of gasoline:"))
    if quantityGasoline < 0:
        print("You entered negative number.")
        break
    else:
        result = convertor(quantityGasoline)
        print(f"{quantityGasoline} gallons is equal to {result} liters.")