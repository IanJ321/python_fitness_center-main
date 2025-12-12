"""
add_class.py
------------
Adds new fitness classes to the list of existing ones
Hosts the create_class function and sorts info in list format, then adds it to fitness_classes
Imports input_util functions to read user input and the list of classes from class_listings to append data
Contains next_class_id from "global" section of fitness_center.py (only class in program that requires it)
"""

# Import
from input_util import read_int, read_nonempty
from class_listings import fitness_classes

next_class_id = 1

# Create new fitness classes and assign them wih an ID
def create_class():
    global next_class_id
    print('\n=== Create Fitness Class ===')
    name = read_nonempty('Class name: ')
    difficulty = input('Difficulty (beginner/intermediate/advanced): ').strip().lower()
    if difficulty not in ('beginner', 'intermediate', 'advanced'):
        print("Unknown difficulty. Defaulting to 'beginner'.")
        difficulty = 'beginner'
    capacity = read_int('Capacity: ', min_value=1)

    fitness_class = {
        'id': next_class_id,
        'name': name,
        'difficulty': difficulty,
        'capacity': capacity,
        'enrolled_ids': [],
    }
    fitness_classes.append(fitness_class)
    print(f'Fitness class created with id {next_class_id}')
    next_class_id += 1
