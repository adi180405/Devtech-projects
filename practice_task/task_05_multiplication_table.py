# Task 5: Generate a multiplication table using a loop

number = int(input("Enter a number: "))

print(f"\nMultiplication table of {number}")
for multiplier in range(1, 11):
    print(f"{number} x {multiplier} = {number * multiplier}")
