import os
from datetime import datetime, timedelta, timezone

class JournalManager:
    def  __init__(self):
        self.filename = "journal.txt"

    def add_entry(self):
        try:
            f= open("journal.txt","a")
            entry = input("Enter your journal entry:")
            date=datetime.now()
            f.write(str(date) + ":" + entry + "\n")
            f.close()
            print("Enter added successfully !")

        except Exception :
            print("Error while adding entry.")

    def view_entries(self):
        try:
            with open(self.filename,"r") as file:
                data = file.read()

            if data:
                print("\nYour Journal Entries:")
                print(data)
            else:
                print("No journal entries found !")
        except FileNotFoundError:
            print("Error: The journal file does not exist.")
            print("Please add a new entry first.")
        except PermissionError:
            print("Error: Permission denied.")

    def search_entry(self):
        try:
            keyword = input("Enter a keyword or date to search:")
            f=open("journal.txt","r")
            found=False

            for line in f:
                if keyword.lower() in line.lower():
                    print(line)
                    found=True
            if not found:
                print("No matching entry found. ")
            f.close() 
        except FileNotFoundError:
         print ("File not found.")    
       
    def delete_entries(self):
        try:
            if not os.path.exists(self.filename):
                print("No journal entries to delete.")
                return
            confirm = input("Are you sure you want to delete all entries? (yes/no):")
            if confirm.lower() =="yes":
                with open(self.filename,"w")as file:
                    pass
                os.remove(self.filename)
                print("All journal entries have been deleted.")
            else:
                print("Deletion cancelled.")  

        except FileNotFoundError:
                    print("File not found.")   
        except PermissionError:
                    print("Permission denied.")     

    def menu(self):
        while True:
            print("\nWelcome to Personal Journal Manager!")
            print('''Please select an option:
                    1.Add a New Entry
                    2.View All Entries
                    3.Search for an Entry
                    4.Delete All Entries
                    5.Exit''')

            try:
                choice = int(input("\nEnter your choice:"))

                if choice == 1:
                    self.add_entry()
                elif choice == 2:
                    self.view_entries()
                elif choice == 3:
                    self.search_entry()
                elif choice == 4:
                    self.delete_entries()
                elif choice == 5:
                    print("Thank you for using Personal Journal Manager. Goodbye!!")
                    break
                else:
                    print("Invalid option. Please select a valid option from the menu.")

            except ValueError:
                print("Invalid input. Please enter a number.")
            except OSError:
                print("Error:A file operation failed.")

obj = JournalManager()
obj.menu()                         
