# initiate the class
class Employee:
    # # special method/magic method/dunder method - constructor 
    def __init__(self):
        self.id = 123
        self.salary = 50000
        self.designation = 'SDE'

    def travel(self, destination):
        print(f"Employee is travelling to {destination}")


# object creation MUST be outside the class
sam = Employee()
sam.name = "sam kumar"
# Attribute created outside the constructor
# print(sam.name)

#Printing Attribute
# print(sam.salary)

#Calling a Method 
sam.travel("Goa")

