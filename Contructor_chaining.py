# contructor chaining : calling or invoking the contructor of parent class inside the contructor of child class that is called contructor chaining.
#there are 3 ways of contructor chaining 
## super().__init__(self,args) : super it is method that will give the address of parent class 
## super(child_class_name,self).__init__(args)
# parent_class_name.__init__(self,args): 

class Vechile:
    def __init__(self, veh_num,veh_type):
        self.veh_num=veh_num
        self.veh_type=veh_type

class Bike(Vechile):
    def __init__(self, veh_num,veh_type,bike_name, bike_model):
        super().__init__(veh_num,veh_type)
        self.bike_name=bike_name
        self.bike_model=bike_model

    def dis_bike_details(self):
        print(self.veh_num,self.veh_type,self.bike_name,self.bike_model)

b1 =Bike('MP20NM2345','Petrol','Royal Enfield','Classic 350')
b1.dis_bike_details()

class Account:
    def __init__(self,acc_num,bal):
        self.bal=bal
class savingAccount