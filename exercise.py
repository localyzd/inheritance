# Inheritance Practice Exercise: Appliance Classes

# ============================================================================
# Task 1: Define a Base Class
# ============================================================================
# Define a base class called `Appliance` with the following attributes:
# - name (a string)
# - brand (a string)
# Add a method `display_info` to the `Appliance` class that returns the name and brand as a string.

class Appliance:
    # Write your code here
    def __init__(self, name, brand):
        self.name = name
        self.brand = brand

    def display_info(self):
        return f"\nName: {self.name}\nBrand: {self.brand}"


# ============================================================================
# Task 2: Define Child Classes
# ============================================================================
# Define two child classes that inherit from `Appliance`:
# - `WashingMachine`
#   - Additional attribute: `load_capacity` (an integer)
#   - Method: `wash_clothes`, which prints a message about washing clothes with the load capacity.
# - `Refrigerator`
#   - Additional attribute: `temperature` (an integer)
#   - Method: `cool_food`, which prints a message about cooling food with the temperature.
# Make sure that the `display_info` method in each child class includes information about the
# extra attribute.

class WashingMachine(Appliance):
    # Write your code here
    def __init__(self, name, brand, load_capacity):
        super().__init__(name, brand)
        self.load_capacity = load_capacity

    def display_info(self):
        return f"{super().display_info()}\nLoad Capacity: {self.load_capacity}"

    def wash_clothes(self):
        print(f"{self.name} is washing clothes with {self.load_capacity} capacity")


class Refrigerator(Appliance):
    # Write your code here
    def __init__(self, name, brand, temperature):
        super().__init__(name, brand)
        self.temperature = temperature

    def display_info(self):
        return f"{super().display_info()}\nTemperature: {self.temperature}"

    def cool_food(self):
        print(f"{self.name} is cooling food at {self.temperature}")


# ============================================================================
# Task 3: Initialize Objects
# ============================================================================
# Create objects of both `WashingMachine` and `Refrigerator` classes with appropriate values.

washing_machine_example = WashingMachine("Cycles", "Big Wash", 20)
refrigerator_example = Refrigerator("Chiller", "Big Cool", 35)


# ============================================================================
# Task 4: Use the Methods
# ============================================================================
# Use the `display_info`, `wash_clothes`, and `cool_food` methods on your objects 
# and print the results.

print(washing_machine_example.display_info())
print(refrigerator_example.display_info())

washing_machine_example.wash_clothes()
refrigerator_example.cool_food()
