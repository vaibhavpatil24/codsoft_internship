import random
import string

def generate_password(length):
    if length < 4:
        print("Password length should be at least 4 for good complexity.")
        return None
    elif length > 10:
        print("Maximum allowed password length is 10.")
        return None
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    symbols = string.punctuation


    password = [
        random.choice(lowercase),
        random.choice(uppercase),
        random.choice(digits),
        random.choice(symbols)
    ]
    all_characters = lowercase + uppercase + digits + symbols
    password += random.choices(all_characters, k=length - 4)


    random.shuffle(password)


    return ''.join(password)

try:
    length = int(input("Enter the desired password length: "))
    password = generate_password(length)
    if password:
        print("Generated Password:", password)
except ValueError:
    print("Please enter a valid number for password length.")
