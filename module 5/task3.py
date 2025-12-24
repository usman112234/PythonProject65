#Write a program that asks the user for an integer and tells if the number is a prime number.
#Prime numbers are number that are only divisible by one or the number itself.
#For example, 13 is a prime number as it can only be divided by 1 or 13 so that the result is an integer.
#On the other hand, 21 is not a prime number as it is divisible by 3 and 7.

userInput = int(input("Enter an integer: "))
if userInput < 2:
    print(f"{userInput} is not a prime number.")
else:
    for i in range(2, userInput):
        if userInput % i == 0:
            print(f"{userInput} is not a prime number.")
            break
    else:
        print(f"{userInput} is a prime number.")