#This program demonstrates a Car class.
class Car:
    def __init__(self):
        self.gear = 0
        self.speed = 0
    #Method to change the gear.
    def set_gear(self, gear):
        self.gear = gear
        print(f'Gear set to {self.gear}.')
    #method to accelarate the car.
    def get_gear(self):
        return self.gear
    def accelerate(self, gear):
        if gear == 1:
            self.speed += 10
        elif gear == 2:
            self.speed += 20
        elif gear == 3:
            self.speed += 30
        return self.speed    
    #Method to slow down the car.
    def decelerate(self, selected_gear):
        current_gear = self.get_gear()
        if selected_gear >= current_gear:
            return self.speed
        elif selected_gear == 2:
            self.speed -= 20
        elif selected_gear == 1:
            self.speed -= 10
        return self.speed
    def change_gear(self,gear):
        self.gear = gear
        return self.gear
        
    
        