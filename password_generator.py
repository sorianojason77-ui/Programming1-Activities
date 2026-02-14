import random
import string

def generate_password(length):
    if length < 4:
        print("Password length should be at least 4.")
        return None

    # Character sets
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    symbols = string.punctuation

    # Ensure at least one character from each set
    password = [
        random.choice(lowercase),
        random.choice(uppercase),
        random.choice(digits),
        random.choice(symbols)
    ]

    # Fill the rest of the password length
    all_characters = lowercase + uppercase + digits + symbols
    password += random.choices(all_characters, k=length - 4)

    # Shuffle to avoid predictable pattern
    random.shuffle(password)

    return "".join(password)


if __name__ == "__main__":
    try:
        length = int(input("Enter desired password length: "))
        password = generate_password(length)

        if password:
            print(f"Generated Password: {password}")

    except ValueError:
        print("Please enter a valid number.")
