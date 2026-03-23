class location:
    def __init__(self, name, description):
        self.name = name
        self.description = description
        self.connections = {}
        self.events = []

    def connect(self, direction, location):
        self.connections[direction] = location

    def get_details(self):
        print(f'\n {self.name}')
        print(f'{self.description}')

        print('\nAvailable paths:')
        for direction in self.connections:
            print(f'  {direction}: {self.connections[direction].name}')

def create_world():
    # Create locations
    forest = location("Enchanted Forest", "A mystical forest filled with magical creatures.")
    castle = location("Ancient Castle", "A grand castle that holds many secrets.")
    village = location("Quiet Village", "A peaceful village where friendly people live.")

    # Connect locations
    forest.connect('east', castle)
    castle.connect('west', forest)
    castle.connect('south', village)
    village.connect('north', castle)

    return forest, castle, village