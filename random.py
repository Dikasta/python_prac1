#here we learn uniform, choice,
#you have large tap initial 1400 is india, just after 1400 to 1730 fall into USA and just after 1730 to 1740 is  Czechia
import random
def getcountry(world):
    c_key =world.keys()
    c_val= world.values()
    weight =0
    for val in c_val:
        weight+=val

    target = random.uniform(0,weight)
    #target =random.uniform(0, weight) # that uniform method generate random int or float values between 0 to 1740(1400+330+10)
    #print(target)
    for key ,val in world.items():
        if val > target:
            print(key)

world = {
    "India": 1400,
    "USA": 330,
    "Czechia": 10
}
getcountry(world)

#--------------------------------
import random

fruits = ["Apple", "Banana", "Mango", "Orange"]

# Picks one item randomly with equal chance for each
selected_fruit = random.choice(fruits) # randomly print single  fruites name after very run
print(selected_fruit)

#=====================
'''This problem is asking you to perform a weighted random choice (sometimes called fitness proportionate selection or a roulette-wheel selection).
Instead of every country having an equal chance of being picked, a country with a higher value (like population) should have a proportionally higher chance of being selected. For example, if India has a weight of 1400 and Czechia has a weight of 10, India is 140 times more likely to be chosen than Czechia.

The Pythonic Solution
Python's built-in random module has a function specifically designed for this called random.choices(). Here is how you can write the function:
Python
'''
import random
from typing import Dict

def getCountry(countries: Dict[str, int]) -> str:
    # Separate the country names (keys) and their weights (values)
    names = list(countries.keys())
    weights = list(countries.values())
    
    # random.choices returns a list, so we grab the first element [0]
    return random.choices(names, weights=weights, k=1)[0]

""" Step-by-Step Explanation
1. Extract Keys and Values: Dictionaries don't have an ordered index, but random.choices() accepts two parallel lists: one for the items (names) and one for their corresponding weights (weights).
    * names = ['India', 'USA', 'Czechia']
    * weights = [1400, 330, 10]
2. random.choices(population, weights, k=1):
    * population: The list of items you want to choose from (names).
    * weights: The relative weights for each item. An item with a weight of 10 is twice as likely to be picked as an item with a weight of 5.
    * k=1: How many items to pick. Since we only want one country name, we set k=1.
3. Return the Result: Because random.choices() always returns a list (even if k=1), we use [0] at the end to extract the single string element inside it."""



