#Write a program that asks the user to enter numbers until they input an empty string to quit.
#At the end, the program prints out the five greatest numbers sorted in descending order.
#Hint:You can reverse the order of sorted list items by using the sort method with the reverse=True argument.

numbers = []

while True:
    userInput = input("Enter a number: ")
    if userInput == "":
        break

    userInput = float(userInput)
    numbers.append(userInput)

sortedNumbers = sorted(numbers, reverse=True)[:5]

print(f"Sorted numbers in descending order: {sortedNumbers}")