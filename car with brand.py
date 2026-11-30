class car:
    def __init__ (self,brand,model):
        self.brand=brand
        self.model=model
    def move(self):
        print("Drive Bro")
class Boat:
    def __init__(self,brand,model):
        self.brand=brand
        self.model=model
    def move(self):
        print("Sail")
class plane:
    def __init__(self,brand,model):
        self.brand=brand
        self.model=model
    def move(self):
        print("Fly")
car1=car("Ford","Mustang\n")
boat1=Boat("Ibiza","Touring20\n")
plane1=plane("Boeing","747")
for x in(car1,boat1,plane1):
    x.move()
    print("Brand is:",x.brand)
    print("Model is:",x.model)
    
