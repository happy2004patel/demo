
import random
import string

def random_menu():
    while True:
        print('''
Random Operations:
1. Generate Random Number
2. Generate Random List
3. Generate Password
4. Generate OTP
5. Random Sample
6. Dice Game
7. Back to Main Menu
''')

        choice = input("Enter your choice: ")

        if choice == "1":
            print("Random Number:", random.randint(1, 100))

        elif choice == "2":
            n = int(input("Enter list size: "))
            numbers = []
            for i in range(n):
                numbers.append(random.randint(1, 100))
            print("Random List:", numbers)

        elif choice == "3":
            n = int(input("Enter password length: "))
            characters = string.ascii_letters + string.digits + "@#$!"
            password = ""
            for i in range(n):
                password += random.choice(characters)
            print("Generated Password:", password)

        elif choice == "4":
            otp = ""
            for i in range(6):
                otp += str(random.randint(0, 9))
            print("Your OTP:", otp)

        elif choice == "5":
            data = ["Apple", "Banana", "Mango", "Orange", "Grapes"]
            print("Random Sample:", random.sample(data, 3))

        elif choice == "6":
            print("Dice Number:", random.randint(1, 6))

        elif choice == "7":
            break

        else:
            print("Invalid choice! Please try again.")

