class Bird:
    def __init__(self, name, species, color):
        self.name = name
        self.species = species
        self.color = color

    def get_name(self):
        return self.name
    def get_species(self):
        return self.species
    def get_color(self):    
        return self.color
    def set_name(self, name):
        self.name = name
    def set_species(self, species):
        self.species = species
    def set_color(self, color):
        self.color = color
    
class Parrot(Bird):
    def __init__(self, name, species, color, seed_eaten):
        super().__init__(name, species, color)
        self.seed_eaten = seed_eaten
    def get_seed_eaten(self):
        return self.seed_eaten
    def set_seed_eaten(self, seed_eaten):
        self.seed_eaten = seed_eaten
    def fly(self):
        print(f"{self.name} is flying.")