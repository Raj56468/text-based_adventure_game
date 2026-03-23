class character:
    def __init__(self, name, health, attack, defense):
        self.name = name
        self.health = health
        self.attack = attack
        self.defense = defense

    def take_damage(self, damage):
        self.health -= damage
        if self.health < 0:
            self.health = 0

    def is_alive(self):
        return self.health > 0
    
    def attack_character(self, other):
        damage = self.attack - other.defense
        if damage < 0:
            damage = 0
        other.take_damage(damage)
        print(f"{self.name} attacks {other.name} for {damage} damage!")

    def heal(self, amount):
        self.health += amount
        print(f"{self.name} heals for {amount} health points!")

    def character_type(self, assasin, tank, support):
        if assasin:
            print(f"{self.name} is an assassin character with high attack and low defense.")
            print(f"Health: {self.health}, Attack: {self.attack}, Defense: {self.defense}")
        elif tank:
            print(f"{self.name} is a tank character with high health and defense but low attack.")
            print(f"Health: {self.health}, Attack: {self.attack}, Defense: {self.defense}")
        elif support:   
            print(f"{self.name} is a support character with balanced stats and healing abilities.")
            print(f"Health: {self.health}, Attack: {self.attack}, Defense: {self.defense}")
    

def shadow(character):
    character.character_type(assasin=True, tank=False, support=False)
    character.attack = 15
    character.defense = 5
    character.health = 80

def guardian(character):    
    character.character_type(assasin=False, tank=True, support=False)
    character.attack = 5
    character.defense = 15
    character.health = 120

def healer(character):    
    character.character_type(assasin=False, tank=False, support=True)
    character.attack = 10
    character.defense = 10
    character.health = 100


# Example usage
if __name__ == "__main__":
    ask = input("Choose your character (shadow, guardian, healer): ").lower()
    if ask == "shadow":
        print("You have chosen the Shadow character!")
        print("Shadow is an assassin character with high attack and low defense.")
        print("Health: 80, Attack: 15, Defense: 5")

    elif ask == "guardian":
        print("You have chosen the Guardian character!")
        print("Guardian is a tank character with high health and defense but low attack.")
        print("Health: 120, Attack: 5, Defense: 15")

    elif ask == "healer": 
        print("You have chosen the Healer character!")
        print("Healer is a support character with balanced stats and healing abilities.")
        print("Health: 100, Attack: 10, Defense: 10")

