class person:
    def __init__(self,name,age):
        self.name =name
        self.age =age
    def show_details(self):
        print("Name:" ,self.name)
        print("Age:" ,self.age) 

class employee(person):
    def __init__(self,name,age,emp_id,salary):
        super().__init__(name,age)
        self.emp_id =emp_id
        self.salary =salary

    def show_details(self):
        super().show_details()
        print("Employee ID:",self.emp_id)
        print("salary:$" ,self.salary)

class manager(employee):
    def __init__(self, name, age, emp_id, salary,department):
        super().__init__(name, age, emp_id, salary)
        self.department =department

    def show_details(self):
        super().show_details()    
        print("Department:",self.department)
class Developer(employee):
    def __init__(self, name, age, emp_id, salary,language):
        super().__init__(name, age, emp_id, salary)
        self.language=language
    def show_details(self):
        super().show_details()
        print("Language:",self.language)

persons=[]
employees=[]
managers=[]
print("Welcome to the Employee management System !") 

while(True):
    print(''' Choose an operation :  
              1.Create a person 
              2.Create an employee
              3.Create a Manager
              4.Show Details
              5.Exit''')
    choice= int(input("Enter your choice: "))

    if choice ==1:
        name =input("Enter Name: ")
        age =int(input("Enter Age: "))
       
        P=person(name,age)
        persons.append(P)
        print("\nPerson created with name: ",name,"and age: ",age)

    elif choice ==2:
        name =input("Enter Name: ")
        age =int(input("Enter Age: "))
        emp_id=input("Enter employee ID:")
        salary=float(input("Enter salary:"))
        
        e=employee(name,age,emp_id,salary)
        employees.append(e)
        print("\nEmployee created with name: ",name,"age: ",age,"empid:",emp_id,"and salary:$",salary)

    elif choice==3:
        name =input("Enter Name: ")
        age =int(input("Enter Age: "))
        emp_id=input("Enter employee ID:")
        salary=float(input("Enter salary:"))
        department=input("Enter Department:")

        m=manager(name, age ,emp_id ,salary ,department)
        managers.append(m)
        print("\nManager created with name:",name,"age:",age,"empid:",emp_id,"salary:$",salary,"department:",department)

    elif choice ==4:
        print('''choose details to show:
                1.person
                2.employee
                3.manager''')
        ch=int(input("Enter your choice:"))

        if ch==1:
            for p in persons:
                print("\nperson Details:")
                p.show_details()
        elif ch==2:
            for e in employees:
                print("\nemployee Details:")
                e.show_details()
        elif ch==3:
            for m in managers:
                print("\nmanager Details:")
                m.show_details()
        else:
            print("Invalid choice !")

    elif choice ==5:
        print("Exiting the system. All resources have been freed.")    
        break
    else:
        print("Goodbye!")
        