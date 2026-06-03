#This program demostrates classes
class Vehicle:
    def __init__(self):
        self.name = "bus"
        self.max_speed = 180
        self.max_passenger = 60
    def get_name(self):
        return self.name
    def get_max_speed(self):
        return self.max_speed
    def get_max_passenger(self):
        return self.max_passenger
def main():
    vehicle = Vehicle()
    print(f"Getting name of the vehicle: {vehicle.get_name()}")  
    print(f"Getting maximum speed: {vehicle.get_max_speed()}") 
    print(f"Getting maximum passengers : {vehicle.get_max_passenger()}")   
if __name__ == "__main__":
    main()
      