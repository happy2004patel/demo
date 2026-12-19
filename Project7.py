import datetime,time,math,random,time,uuid

from utilities import datetime_tools,file_tools,math_tools,random_tools

def main_menu():
    while True:
      print('''\nMULTI-UTILITY TOOLKIT
                1. Date and Time Operations
                2. File Operations
                3. Mathematical Operations
                4. Random Operations
                5. Generate UUID
                6. Explore Modules
                7. Exit
                ''')

 
        choice = input("Enter your choice: ")

        if choice == "1":
            datetime_tools.datetime_menu()

        elif choice == "2":
            file_tools.file_menu()

        elif choice == "3":
            math_tools.math_menu()

        elif choice == "4":
            random_tools.random_menu()

        elif choice == "5":
            print("Generated UUID:", uuid.uuid4())

        elif choice == "6":
            print("Datetime Module:", dir(datetime))
            print("Math Module:", dir(math))
            print("Random Module:", dir(random))

        elif choice == "7":
            print("Thank you for using Multi-Utility Toolkit!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main_menu()
