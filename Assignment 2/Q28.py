# Check whether a character is a vowel or consonant
character = input("Enter an alphabet: ").lower()
if len(character) == 1 and character.isalpha():
    if character in "aeiou":
        print("Vowel")
    else:
        print("Consonant")
else:
    print("Please enter a single alphabet.")
