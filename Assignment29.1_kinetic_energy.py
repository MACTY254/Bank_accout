#This program calculates object mass using kinetic energy
def kinetic_energy(mass,velocity):
    
    return 0.5 * mass *velocity ** 2
def main():
    mass = float(input("Enter the object mass in kilograms: "))
    velocity = float(input("Enter the object velocity in m/s: "))
    ke = kinetic_energy(mass,velocity)
    print(f"The object kinetic energy is: {ke:.2f}")
main()