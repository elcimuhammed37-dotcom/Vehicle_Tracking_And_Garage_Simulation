class Vehicle:
    def __init__(self,brand,model,production_year,fuel_level,plate):
        self.plate=plate.upper().replace(" ","")
        self.brand=brand
        self.model=model
        self.production_year=production_year
        self._fuel_level=0
        self.fuel_level=fuel_level
        self.engine_state=False
        self._km=0

    def drive(self,km):
        if (self.engine_state==False):
            print("WARNING ! Engine is not running")
        elif (km<=0):
            print("WARNING ! must be greater than 0")
        elif (self.fuel_level < (km/10)):
            print("UNFORTUNATELY! FUEL IS insufficient")
        else:
            self._km+=km
            self.fuel_level-=(km/10)
            print(f"driving summary: you covered {km} kilometers")    


    def refuel(self , added_fuel):
        if (self.engine_state==True):
            print("WARNING ! Cannot refuel while the engine is running")
        elif (added_fuel<=0):
            print("WARNING ! Added fuel must be greater than 0")
        elif (self.fuel_level+added_fuel>100):
            print("WARNING ! Tank capacity not enough")
        else:
            self.fuel_level+=added_fuel
            print(f"Current fuel level ->{self.fuel_level}")


    @property
    def km(self):
        return self._km
   
    @property
    def fuel_level(self):                                 
        return self._fuel_level
    
    @fuel_level.setter
    def fuel_level(self,value):
        if (value<0 or value>100):
            print(" value must be between 0 and 100")
        else:
            self._fuel_level=value

    def show_info(self):
        print(f" brand ->{self.brand} model ->{self.model} plate ->{self.plate}")
        print(f" production year ->{self.production_year} fuel level ->{self.fuel_level}")
        print(f" engine state ->{self.engine_state}")
        print(f" Vehicle's km ->{self.km}")

    def start_engine(self):
        if (self.engine_state==True):
            print("ENGINE ALREADY STARTED")
        else:
            self.engine_state=True
            print("the engine started")

    def stop_engine(self):
        if (self.engine_state==False):
            print("ENGINE ALREADY STOPPED")
        else:
            self.engine_state=False
            print("the engine stopped")


class Garage:
    def __init__(self,name,capacity):
        self.name=name
        self.capacity=capacity
        self.vehicles=dict()

    def add_vehicle(self,vehicle):
        if (vehicle.plate in self.vehicles):
            print(f" the {vehicle.plate} is already in the garage")
        elif (len(self.vehicles)==self.capacity):
            print("WARNING ! Garage capacity is not enough")
        else:
            self.vehicles[vehicle.plate]=vehicle
            print(f"Vehicle {vehicle.plate} has been successfully added")

    def remove_vehicle(self,wanted_plate):
        wanted_plate=wanted_plate.upper().replace(" ","")
        if (wanted_plate not in self.vehicles):
            print("searched plate was not found")
        else:
            self.vehicles.pop(wanted_plate)
            print(f"Vehicle {wanted_plate} has been successfully deleted")
    
    def find_vehicle(self,wanted_plate):
        wanted_plate=wanted_plate.upper().replace(" ","")
        if (wanted_plate in self.vehicles):
            self.vehicles[wanted_plate].show_info()
        else:
            print(f" {wanted_plate} was not found")

    def list_garage(self):
        occupancy_rate=(len(self.vehicles) / self.capacity)*100
        print(f"{self.name} Garage occupancy rate -> {occupancy_rate}% ")
        if (not self.vehicles):
            print(" The garage is empty")
        else:
            for value in self.vehicles.values():
                value.show_info()

v1=Vehicle("skoda","kodiaq",2019,50,"34 bvb 984")
v2=Vehicle("Volkswagen","passat",2022,40,"63 bey 34")
v3=Vehicle("BMW","520i",2012,80,"06 tek 01")
garage1= Garage("Makina vadi",2)

garage1.add_vehicle(v1)
garage1.add_vehicle(v2)
garage1.add_vehicle(v1)
garage1.add_vehicle(v3)
garage1.list_garage()
garage1.find_vehicle(v2.plate)
garage1.remove_vehicle(v2.plate)
garage1.add_vehicle(v3)
garage1.list_garage()


v1.start_engine()
v2.drive(300)
v2.start_engine()
v2.drive(300)
v2.drive(300)

v1.refuel(30)
v1.stop_engine()
v1.refuel(40)

v1.show_info()
v2.show_info()