# Encapsulation there are 3 type of access modifier
# public AM
# protected AM
# private AM

# by default all the data members is public 
# single under score in begnning to make data member as a protected data member.

# class Demo:
#     s = 'Sum'
#     def display(self):
#         print(self.s)
# ob1 = Demo()
# print(ob1.s)
# ob1.display()
class ATM:
    atmname='sbi ATM'
    atmloc = 'Railway station'
    _atmlocpin='1234455667'
    def display(self):
        print(self.atmname,self.atmloc)
        print(self._atmlocpin)
ob1 = ATM()
print(ob1._atmlocpin)
ob1.display()
