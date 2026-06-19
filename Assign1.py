"""Store your full name in a variable. Write a program that 
shifts every letter forward by the number of characters in your first name (wrapping Z → A). 
Print the encrypted version, then write the reverse function to decrypt it back."""
# Store full name
full_name = "Deborah Joshua"

# Get first name and calculate shift value
first_name = full_name.split()[0]
shift = len(first_name)  # 7

def encrypt(text, shift):
    result = ""

    for char in text:
        if char.isalpha():
            if char.isupper():
                new_char = chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
            else:
                new_char = chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
            result += new_char
        else:
            result += char

    return result

def decrypt(text, shift):
    result = ""

    for char in text:
        if char.isalpha():
            if char.isupper():
                new_char = chr((ord(char) - ord('A') - shift) % 26 + ord('A'))
            else:
                new_char = chr((ord(char) - ord('a') - shift) % 26 + ord('a'))
            result += new_char
        else:
            result += char

    return result

# Encrypt
encrypted_name = encrypt(full_name, shift)
print("Encrypted:", encrypted_name)

# Decrypt
decrypted_name = decrypt(encrypted_name, shift)
print("Decrypted:", decrypted_name)