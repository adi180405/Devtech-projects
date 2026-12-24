# Task 6: Reverse a string and check whether it is a palindrome

original_text = input("Enter a word or text: ")

# Remove spaces and convert to lowercase for a fair comparison.
clean_text = original_text.replace(" ", "").lower()
reversed_text = clean_text[::-1]

print("Original text:", original_text)
print("Reversed text:", original_text[::-1])

if clean_text == reversed_text:
    print("It is a palindrome.")
else:
    print("It is not a palindrome.")
