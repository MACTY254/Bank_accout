# Program stimulates a car behaviour
from car_class import Car
def drive_car():
    my_car = Car()
    drive_status = int(input('Enter 1 to start the car or 0 to stop the car: '))
    while drive_status != 0:
        print('The car is in drive mode. Select gears 1, 2 or 3 to change speed.')
        print(f'The current speed is {my_car.speed} km/h.')
        selected_gear = int(input('select a gear :'))
        current_gear = my_car.change_gear(selected_gear)
        print(f'The curent gear is {my_car.get_gear()}.')
        print(f'The current car speed is {my_car.accelerate(current_gear)} km/h.')
        drive_status = int(input('Enter 1 to continue driving or 0 to stop the car: '))
    print('The car is stopped.')
    
def decelerate_car():
    my_car = Car()
    drive_status = int(input('Enter 1 to start the car or 0 to stop the car: '))
    while drive_status != 0:
        print('The car is in drive mode. Select gears 1, 2 or 3 to change speed.')
        print(f'The current speed is {my_car.speed} km/h.')
        selected_gear = int(input('select a gear :'))
        current_gear = my_car.change_gear(selected_gear)
        print(f'The curent gear is {my_car.get_gear()}.')
        print(f'The current car speed is {my_car.decelerate(current_gear)} km/h.')
        drive_status = int(input('Enter 1 to continue driving or 0 to stop the car: '))
    print('The car  has stopped.')
    
if __name__ == '__main__':
    drive_car()
    decelerate_car()

        
    
    
    