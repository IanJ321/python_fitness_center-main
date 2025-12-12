"""
add_trainers.py
---------------
Adds new trainers to the list of existing ones
Uses the add_trainer function to gather information and sort it into appropriate list form to be added to
trainers list in trainer_listings
Imports from input_util to prevent empty responses and from trainer_listings to access the list of current
trainers
Contains next_trainer_id from "global" section of fitness_center.py (only class in program that requires it)
"""

# Import required functions
from input_util import read_nonempty
from trainer_listings import trainers

next_trainer_id = 1

# Add new trainers to the list of current trainers
def add_trainer():
    global next_trainer_id
    print('\n=== Add Trainer ===')
    name = read_nonempty('Trainer name: ')
    specialty = read_nonempty('Specialty (e.g., yoga, strength, cardio): ')
    schedule = []
    print('Enter trainer availability (e.g., Mon 9-11). Leave blank to stop.')
    while True:
        slot = input('Availability: ').strip()
        if not slot:
            break
        schedule.append(slot)

    trainer = {
        'id': next_trainer_id,
        'name': name,
        'specialty': specialty,
        'schedule': schedule,
    }
    trainers.append(trainer)
    print(f'Trainer added with id {next_trainer_id}')
    next_trainer_id += 1
