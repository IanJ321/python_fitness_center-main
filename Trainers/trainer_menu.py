"""
trainer_menu.py
---------------
Shows the trainers menu when the user selects option 3 in the main menu
Lists menu options and continues program per user input
Imports functions from input_util and from other classes within the Trainers folder
"""

# Import required functions
from input_util import read_int, pause
from add_trainers import add_trainer
from schedule import update_trainer_schedule
from trainer_listings import list_trainers

# List options, follow user input, go back to main menu if asked
def trainer_menu():
    while True:
        print('\n=== Trainer Menu ===')
        print('1. Add trainer')
        print('2. List trainers')
        print('3. Update trainer schedule')
        print('4. Back to main menu')
        choice = read_int('Choice: ', min_value=1, max_value=4)

        if choice == 1:
            add_trainer()
        elif choice == 2:
            list_trainers()
        elif choice == 3:
            update_trainer_schedule()
        elif choice == 4:
            break

        pause()
        