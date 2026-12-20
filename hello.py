# Ask for the user's name, favorite color, and favorite hobby, then respond to each answer.

print("What is your name")
# input() waits for the user to type a response and press Enter.
input_name = input()
# The + operator joins the greeting, the name, and the rest of the message.
print("Hello, " + input_name + "! Nice to meet you.")

print("What is your favorite color? ")
# Store the user's color so it can be used in the response.
favorite_color = input()
print("Wow! " + favorite_color + " is a beautiful color!")

# end="" keeps the input prompt on this same line instead of moving to a new line.
print(f"What is your favorite hobby? ",end="")   
# Store the user's hobby and include it in a friendly response.
favorite_hobby = input()
print("That's great! " + favorite_hobby + " sounds like a lot of fun!")

# Keep the original answer in input_name and use name for the string examples.
name = input_name
# strip() removes whitespace from the beginning and end, but not from the middle.
name = name.strip()
print("Your name is: " + name)

# capitalize() makes the first character uppercase and the remaining characters lowercase.
name = name.capitalize()
print("Your name with the first letter capitalized is: " + name)

# These examples change the same name variable, one step at a time.
# upper() returns a version with every letter in uppercase.
name = name.upper()
print("Your name in uppercase is: " + name)

# lower() returns a version with every letter in lowercase.
name = name.lower()
print("Your name in lowercase is: " + name)

# replace() removes ordinary spaces by replacing each one with an empty string.
name = name.replace(" ", "")
print("Your name without spaces is: " + name)

# len() counts the characters in the current name (after spaces were removed).
name_length = len(name)
print("The length of your name is: " + str(name_length) + " characters.")

# [::-1] uses slicing to read the characters from the end back to the start.
name_reversed = name[::-1]
print("Your name reversed is: " + name_reversed)

# String indexes start at 0, so index 0 is the first character.
# This needs a non-empty name; otherwise, Python raises an IndexError.
name_first_letter = name[0]
print("The first letter of your name is: " + name_first_letter) 

# Index -1 means the last character of a string.
name_last_letter = name[-1]
print("The last letter of your name is: " + name_last_letter)

# // divides and rounds down to choose an index near the middle.
# For an even number of characters, this selects the character just right of center.
name_middle_letter = name[name_length // 2]
print("The middle letter of your name is: " + name_middle_letter)

# Keep each character that is not a vowel, then join those characters with no separator.
name_without_vowels = ''.join([letter for letter in name if letter.lower() not in 'aeiou'])
print("Your name without vowels is: " + name_without_vowels)

# [1:-1] keeps the characters between the first and last; it excludes both ends.
# As written, this puts asterisks around the inner part, not around the full name.
name_with_asterisks = '*' + name[1:-1] + '*'
print("Your name with asterisks around it is: " + name_with_asterisks)

# join() places a dash between each pair of neighboring characters.
name_with_dashes = '-'.join(name)
print("Your name with dashes between letters is: " + name_with_dashes)

# This does the same as above, but uses underscores as the separator.
name_with_underscores = '_'.join(name)
print("Your name with underscores between letters is: " + name_with_underscores)

# Start again from the original input, remove outside whitespace, and title-case it.
# title() makes the start of each word uppercase and the other letters lowercase.
name = input_name.strip().title()
# Display the title-cased version.
print("Your name in title case is: " + name)
