#Write a program that asks the user how many dice to roll.
#The program rolls all the dice once and prints out the sum of the numbers.
#Use a for loop.

import random

diceNumber = int(input("How many dice you want to roll: "))

totalSum = 0

for i in range(diceNumber):
    roll = random.randint(1, 6)
    totalSum += roll

print(f"The total sum of the rolls is: {totalSum}")