'''
Write a function that checks if a string is a palindrome,
ignoring spaces and case, only consider alphabetic characters
for the comparison.
'''

def echo_validator(text: str) -> bool:
    original = text.replace(" ", "").lower()
    reverse = original[::-1]
    return original == original[::-1]


print(echo_validator("Hola"))