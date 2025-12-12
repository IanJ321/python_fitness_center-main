"""
member_menu.py
--------------
Shows the members menu when the user selects option 1 in the main menu
Lists menu options and continues program per user input
Imports functions from input_util and from other classes within the Members folder
"""

# Import required functions
from input_util import pause, read_int
from member_listings import list_members
from change_members import add_member, deactivate_member
from billing import add_charge_to_member, apply_payment_from_member

# List options, follow user input, go back to main menu if asked
def member_menu():
    while True:
        print('\n=== Member Menu ===')
        print('1. Add member')
        print('2. List members')
        print('3. Deactivate member')
        print('4. Add charge to member')
        print('5. Record payment from member')
        print('6. Back to main menu')
        choice = read_int('Choice: ', min_value=1, max_value=6)

        if choice == 1:
            add_member()
        elif choice == 2:
            list_members()
        elif choice == 3:
            deactivate_member()
        elif choice == 4:
            add_charge_to_member()
        elif choice == 5:
            apply_payment_from_member()
        elif choice == 6:
            break

        pause()
