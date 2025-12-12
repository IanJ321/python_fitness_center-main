"""
schedule.py
-----------
Hosts the update_trainer_schedule function to review and modify a trainer's current schedule
Uses print and input functions to review and modify info 
Imports from input_util to read integers and from trainer_listings to check trainer ID and verify info
"""

# Import required functions
from input_util import read_int
from trainer_listings import list_trainers, find_trainer_by_id

# View a trainer's current schedule and alter it as necessary
def update_trainer_schedule():
    print('\n=== Update Trainer Schedule ===')
    list_trainers(show_schedule=False)
    tid = read_int('Enter trainer id: ')
    trainer = find_trainer_by_id(tid)
    if trainer is None:
        print('Trainer not found.')
        return

    print('Current schedule:')
    for s in trainer['schedule']:
        print(f'- {s}')

    print('1. Replace schedule')
    print('2. Add to schedule')
    choice = read_int('Choice: ', min_value=1, max_value=2)

    if choice == 1:
        trainer['schedule'] = []
        print('Enter new availability (blank to finish):')
        while True:
            slot = input('Availability: ').strip()
            if not slot:
                break
            trainer['schedule'].append(slot)
    else:
        print('Enter additional availability (blank to finish):')
        while True:
            slot = input('Availability: ').strip()
            if not slot:
                break
            trainer['schedule'].append(slot)

    print('Updated schedule:')
    for s in trainer['schedule']:
        print(f'- {s}')

