from world import create_world

current_location = create_world()[0]  # Start in the forest

while True:
    current_location.get_details()

    move = input("Where do you want to go? (north/south/east/west) ").lower()

    if move in current_location.connections:
        current_location = current_location.connections[move]
    else:
        print("You can't go that way!") 

class Location:
    def __init__(self, name, description):
        self.name = name
        self.description = description
        self.connections = {}
        self.enemies = []
        self.npcs = []

forest.enemies.append("Goblin")
cave.enemies.append("Troll")
village.npcs.append("Villager")


if __name__ == "__main__":
    main()
    
