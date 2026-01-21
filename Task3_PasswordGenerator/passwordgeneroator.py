import random
import string

def generate_password():
    length = int(input("Enter password length: "))
    print("\nChoose password complexity:")
    print("1. Letters only")
    print("2. Letters + Numbers")
    print("3. Letters + Numbers + Symbols")

    choice = input("Enter choice (1/2/3): ")

    if choice == "1":
        characters = string.ascii_letters
    elif choice == "2":
        characters = string.ascii_letters + string.digits
    elif choice == "3":
        characters = string.ascii_letters + string.digits + string.punctuation
    else:
        print("Invalid choice")
        return

    password = "".join(random.choice(characters) for _ in range(length))
    print("\nGenerated Password:", password)

while True:
    generate_password()
    again = input("\nGenerate another password? (y/n): ")
    if again.lower() != "y":
        print("Password Generator closed.")
        break
