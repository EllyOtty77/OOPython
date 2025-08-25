# Base Class
class Person:
    def __init__(self, name, age):
        self.name = name        # public attribute
        self._age = age         # protected attribute (encapsulation hint)

    def introduce(self):
        return f"Hi, I'm {self.name}, {self._age} years old."

# Derived Class
class Superhero(Person):
    def __init__(self, name, age, alias, power):
        super().__init__(name, age)   # Call parent constructor
        self.alias = alias
        self.power = power

    def use_power(self):
        return f"{self.alias} uses {self.power}!"

    # Polymorphism: power works differently depending on hero
    def fight_crime(self):
        return f"{self.alias} is saving the city with {self.power}!"

# Another Subclass for polymorphism demonstration
class Villain(Person):
    def __init__(self, name, age, evil_plan):
        super().__init__(name, age)
        self.evil_plan = evil_plan

    def fight_crime(self):
        return f"{self.name} laughs maniacally and executes the plan: {self.evil_plan}"

# Example Usage
if __name__ == "__main__":
    hero = Superhero("Clark Kent", 30, "Superman", "super strength")
    villain = Villain("Lex Luthor", 45, "World Domination")

    print(hero.introduce())         # From Person
    print(hero.use_power())         # From Superhero
    print(hero.fight_crime())       # Polymorphic method

    print(villain.introduce())      # From Person
    print(villain.fight_crime())    # Different version of fight_crime
