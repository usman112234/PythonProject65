def even (numbers):
    even_numbers = []
    for number in numbers:
        if number % 2 == 0:
            even_numbers.append(number)
    return even_numbers

numbers = list(map(int, input("Enter number: ").split()))
result = even(numbers)
print("Original list:", numbers)
print("Even numbers:", result)