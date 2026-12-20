
import secrets
import string

print("===== PASSWORD GENERATOR =====")

while True:
    try:
        length = int(input("Enter password length: "))

        if length < 8:
            print("Password length must be at least 8.")
            continue

        if length > 128:
            print("Password length cannot exceed 128.")
            continue

        break

    except ValueError:
        print("Invalid input! Please enter a number.")

characters = string.ascii_letters + string.digits + string.punctuation

password = ""

for i in range(length):
    password += secrets.choice(characters)

print("\nGenerated Password:", password)
print("Password generated successfully!")
