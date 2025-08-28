# Write a program to accept any character from the user; determine whether it is – a letter in the upper case, lower case, digit, or a special symbol. (Hint: Use ASCII values.)
char = input("Enter a single character: ")

#  only one character is entered
if len(char) != 1:
    print("Please enter only one character.")
else:
    ascii_value = ord(char)

# Check character type using ASCII ranges
    if 65 <= ascii_value <= 90:
        print("It is an uppercase letter.")
    elif 97 <= ascii_value <= 122:
        print("It is a lowercase letter.")
    elif 48 <= ascii_value <= 57:
        print("It is a digit.")
    else:
        print("It is a special symbol.")
'''
ASCII Hints:
'A'–'Z' → 65 to 90 (Uppercase)

'a'–'z' → 97 to 122 (Lowercase)

'0'–'9' → 48 to 57 (Digits)

Everything else → Special Symbols
'''