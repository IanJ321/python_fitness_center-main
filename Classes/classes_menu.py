"""
classes_menu.py
---------------
Shows the classes menu when the user selects option 2 in the main menu
Lists menu options and continues program per user input
Imports functions from input_util and from other classes within the Classes folder
"""

# Import required functions
from input_util import read_int, pause
from add_class import create_class
from class_listings import list_classes
from enrollment import list_class_roster, enroll_member_in_class

# List options, follow user input, go back to main menu if asked
def classes_menu():
    while True:
        print('\n=== Classes Menu ===')
        print('1. Create fitness class')
        print('2. List fitness classes')
        print('3. Enroll member in class')
        print('4. Show class roster')
        print('5. Back to main menu')
        choice = read_int('Choice: ', min_value=1, max_value=5)

        if choice == 1:
            create_class()
        elif choice == 2:
            list_classes()
        elif choice == 3:
            enroll_member_in_class()
        elif choice == 4:
            list_class_roster()
        elif choice == 5:
            break

        pause()
