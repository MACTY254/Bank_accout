#This program demonstrates the birds class
from inheritance import Parrot
def main():
    # create an object from the bird class
    # The bird is a parrot has a curved beak, strong claws and ability to mimic human speech
    parrot = Parrot("Parrot", "Curved beak", "Strong claws", "Sunflower seeds")

    # Display birds chracteristics
    print('Name:', parrot.get_name())
    print('Species:', parrot.get_species())
    print('Color:', parrot.get_color())
    print('Seed_eaten:', parrot.get_seed_eaten())

# Call the main function
if __name__ == '__main__':
    main()
    
    