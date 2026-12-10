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
    def up_sal(self,new_sale):
        self.empsal=new_sale

    def bonus(self,bonus_per):
        bonus_money=(self.empsal*bonus_per)/100
        self.empsal=self.cal_sal(self.bal,bonus_money)

    @staticmethod
    def cal_sal(a,b):
        return a+b


    @classmethod
    def dcm(cls):
        print(cls.Comp_name,cls.comp_type,cls.comp_loc)
    @classmethod
    def chg_loc(cls,new_loc):
        cls.comp_loc=new_loc

    


emp1=Company('Ayush','EMP1042',100000)
##print(emp1.name,emp1.empid,emp1.empsal)
emp2=Company('Arjit','EMP6969',500000)
##print(emp2.name,emp2.empid,emp2.empsal)
##emp1.display()
##emp2.up_sal(2000000)
##emp2.display()
emp1.dcm()
emp2.chg_loc('delhi')
emp2.dcm()
emp1=Company('Ayush','EMP1042',1000000)
emp2=Company('Arjit','EMP6969',500000)

emp1.display()
emp1.bonus(5)
emp1.display()
# emp2.display()
# emp2.up_sal(2000000)
# emp2.display()
# emp1.dcm()
# emp1.chg_loc('Delhi')

## Types of methods
## 1. object method -> method that is use to access and modified the object members that method is know as object method.
## 2. class method -> method that is use to access and modified the class members that method is know as class method.
## 3. static method -> method that is suporting method for the both method.
## for creating the starting method we need @staticmethod as a decorator.

## for creating the class method we need @classmethod as a decorator.
## Decorator are the function that is use to create extra information to the main tasks without modifing it.
