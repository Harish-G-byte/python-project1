class Electricvehicle:
    def __init__(self,battery_capacity):
        self.battery_capacity=battery_capacity
    def charge(self):
        return f"charging{self.battery_capacity} kwh battery."

class gasolineVehicle:
    def __init__(self,fuel_capacity):
        self.fuel_capacity=fuel_capacity
    def refuel(self):
        return f"refueling{self.fuel_capacity} gallon fuel tank."

class hybridcar(Electricvehicle,gasolineVehicle):
    def __init__(self,battery_capacity,fuel_capacity):
        Electricvehicle .__init__(self,battery_capacity)
        gasolineVehicle .__init__(self,fuel_capacity)
    def drive(self):
        return "Driving using a combination of electric and gasoline vehicle"

my_hybrid=hybridcar(battery_capacity=10,fuel_capacity=12)
print(my_hybrid.charge())
print(my_hybrid.refuel())
print(my_hybrid.drive())
