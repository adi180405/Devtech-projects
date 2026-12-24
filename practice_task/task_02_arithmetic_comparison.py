# Task 2: Arithmetic and comparison operations

first_number = float(input("Enter first number: "))
second_number = float(input("Enter second number: "))

print("\n----- ARITHMETIC OPERATIONS -----")
print("Addition:", first_number + second_number)
print("Subtraction:", first_number - second_number)
print("Multiplication:", first_number * second_number)

if second_number != 0:
    print("Division:", first_number / second_number)
    print("Floor division:", first_number // second_number)
    print("Modulus:", first_number % second_number)
else:
    print("Division, floor division and modulus are not possible with zero.")

print("\n----- COMPARISON OPERATIONS -----")
print("First > Second:", first_number > second_number)
print("First < Second:", first_number < second_number)
print("First == Second:", first_number == second_number)
print("First != Second:", first_number != second_number)
print("First >= Second:", first_number >= second_number)
print("First <= Second:", first_number <= second_number)
