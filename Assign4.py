#Combine your full name + your mother's full name + the street you grew up on into one string.
# Find: total characters (no spaces), unique letters as a set, vowel percentage, 
# the most repeated letter, and whether the string contains all 5 vowels.
# Step 1: Combine all strings
full_name = "Deborah Joshua"
mother_name = "Mary Uka"
street = "No. 2 Okwe Str."

combined_string = full_name + mother_name + street
print(f"Combined string: {combined_string}")

#Total characters with no spaces
no_spaces = combined_string.replace(" ", "")
total_chars = len(no_spaces)

#Unique letters as a set - convert to lowercase, ignore numbers/punctuation
letters_only = ""
for char in combined_string.lower():
    if char.isalpha(): # Keep only a-z
        letters_only += char

unique_letters = set(letters_only)

#Vowel percentage
vowels = "aeiou"
vowel_count = 0
for char in letters_only:
    if char in vowels:
        vowel_count += 1

vowel_percentage = (vowel_count / len(letters_only) * 100) if letters_only else 0

#Most repeated letter
letter_freq = {}
for char in letters_only:
    if char in letter_freq:
        letter_freq[char] += 1
    else:
        letter_freq[char] = 1

most_repeated = max(letter_freq, key=letter_freq.get)
most_repeated_count = letter_freq[most_repeated]

#Check if all 5 vowels are present
vowels_in_string = set()
for char in letters_only:
    if char in vowels:
        vowels_in_string.add(char)

has_all_vowels = len(vowels_in_string) == 5

#Print formatted report
print("VOWEL DNA TEST REPORT")
print(f"Total characters (no spaces): {total_chars}")
print(f"Unique letters: {sorted(unique_letters)}")
print(f"Total unique letters: {len(unique_letters)}")
print(f"Vowel count: {vowel_count} / {len(letters_only)}")
print(f"Vowel percentage: {vowel_percentage:.1f}%")
print(f"Most repeated letter: '{most_repeated}' appears {most_repeated_count} times")
print(f"Contains all 5 vowels: {has_all_vowels}")
print(f"Vowels found: {sorted(vowels_in_string)}")