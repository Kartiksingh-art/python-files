## Initilization : the method that is use to initilize the object number inside the class,its is called constructin 
class Company:
    Comp_name = 'Google'
    comp_loc='USA'
    comp_type='IT'
    def __init__(self,name,empid,empsal):
        self.name = name
        self.empid=empid
        self.empsal=empsal
    def display(self):
        print(self.name,self.empid,self.empsal)
        

emp1=Company('Ayush','EMP1042',100000)
##print(emp1.name,emp1.empid,emp1.empsal)
emp2=Company('Arjit','EMP6969',500000)
##print(emp2.name,emp2.empid,emp2.empsal)

emp2.display()
emp1.display()

## Types of methods
## 1. object method -> method that is use to access and modified the object members that method is know as object method.
## 2. class method 
## 3. static method 