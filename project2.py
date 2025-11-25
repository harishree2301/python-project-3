class Employee:
    def __init__(self,empid,name,age,salary):
        self.empid=empid
        self.name=name
        self.age=age
        self.salary=salary
    def getview(self):
        print(f"Id :{self.empid} Name : {self.name}  Age:{self.age} Salary : {self.salary}")
class Manager(Employee):  
    def __init__(self,empid,name,age,salary,department):
        super().__init__(empid,name,age,salary,)
        self.department=department
    def getview(self):
        print(f"Id :{self.empid} Name : {self.name}  Age:{self.age} Salary : {self.salary} Department : {self.department}")
        
class Developer(Employee):  
    def __init__(self,empid,name,age,salary,language):
        super().__init__(empid,name,age,salary)
        self.language=language
    def getview(self):
        print(f"Id :{self.empid} Name : {self.name}  Age:{self.age} Salary : {self.salary} Department : {self.language}")
        
    print("--- Python OOP Project: Employee Management System ---")

emp=[]
man=[]
dev=[]

while True:
    print()
    print("Choose an operation:")
    print("\n1. Create a Employee")
    print("2. Create an Manager")
    print("3. Create a Developer")
    print("4. Show Details")
    print("5. Exit\n")

    choice=int(input("Enter your choice:"))

    if choice==1:
        empid=input("Enter Employee id (example:emp1,mn1):")
        name=input("Enter Name :")
        salary=input("Enter Salary :")
        age=input("Enter Age :")
      
        obj=Employee(empid,name,age,salary)
        emp.append(obj)
        print("Employee added!")

    elif choice==2:
        empid=input("Enter Employee id (example:emp1,mn1) :")
        name=input("Enter Name :")
        salary=input("Enter Salary :")
        age=input("Enter Age :")
        department=input("Enter Department :")

        obj=Manager(empid,name,age,salary,department)
        man.append(obj)
        print("manager added!")
    
    elif choice==3:
        empid=input("Enter Employee id (example:emp1,mn1) :")
        name=input("Enter Name :")
        salary=input("Enter Salary :")
        age=input("Enter Age :")
        language=input("Enter Language :")

        obj=Manager(empid,name,age,salary,language)
        dev.append(obj)
        print("developer added!")
    elif choice==4:
        print(""""Choose details to show:
              1. Employee
              2. Manager
              3. Developer\n""")
        show=int(input("Entere your choice:"))

        if show==1:
            print("Employee Details :")
            for h in emp:
                h.getview()
        elif show==2:
            print("Manager Details :")
            for h in man:
                h.getview()
        elif show==3:
            print("Developer Details :")
            for h in dev:
                h.getview()
        else:
            print("choice is invalid.")

    elif choice==5:
        print("\nExiting the system.All resouces have been freed.\n")
        print("Goodbye!")

    else:
        print("choice is invalid.")