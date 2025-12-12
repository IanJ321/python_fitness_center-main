"""
main.py
-------
Main class of fitness_center.py
Houses and runs the main menu
Imports from various folders and classes in the program
"""

# Import required functions
import sys
from input_util import read_int, pause
from summary import show_summary_report
from Members import member_menu
from Classes import classes_menu
from Trainers import trainer_menu


# List main menu options and follow user input
def main_menu():
    while True:
        print('\n=== Campus Fitness Center Management ===')
        print('1. Manage members')
        print('2. Manage classes')
        print('3. Manage trainers')
        print('4. Show summary report')
        print('5. Exit')
        choice = read_int('Choice: ', min_value=1, max_value=5)

        if choice == 1:
            member_menu()
        elif choice == 2:
            classes_menu()
        elif choice == 3:
            trainer_menu()
        elif choice == 4:
            show_summary_report()
            pause()
        elif choice == 5:
            print('Goodbye!')
            sys.exit(0)

# Run the main function
if __name__ == '__main__':
    main_menu()
