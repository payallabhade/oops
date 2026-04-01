# Create 5 classes of your choice  and write minimum 2 attribute and 1 method in each class
class road :
    def __init__(self,road_name,length):
            self.rd = road_name
            self.len = length
    def display(self):
        print("road_name :",self.rd)
        print("Length:",self.len)
p1 = road("MG Road", 5)

class Medical:
    def __init__(self, medical_name, open_time):
        self.medical_name = medical_name
        self.open_time = open_time

    def display(self):
        print("Medical Name:", self.medical_name, "| Open Time:", self.open_time)
p2 = Medical("HealthCare", "24 Hours")


class TeaStall:
    def __init__(self, stall_name, owner):
        self.stall_name = stall_name
        self.owner = owner

    def display(self):
        print("Tea Stall:", self.stall_name, "| Owner:", self.owner)
p3 = TeaStall("Chai Point", "Raju")

class Rickshaw:
    def __init__(self, driver, number):
        self.driver = driver
        self.number = number

    def display(self):
        print("Rickshaw Driver:", self.driver, "| Number:", self.number)
p4 = Rickshaw("Shyam", "MH12-1234")


class Bakery:
    def __init__(self, shop_name, items):
        self.shop_name = shop_name
        self.items = items

    def display(self):
        print("Bakery Name:", self.shop_name, "| Items:", self.items)

p5 = Bakery("Sweet Bakery", "Cake, Bread")

p1.display()
p2.display()
p3.display()
p4.display()
p5.display()