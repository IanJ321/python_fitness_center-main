"""
summary.py
----------
Provides a brief rundown of current members, classes, and trainers without having to find info through each
individual menu
Imports from input_util to prevent large prints, and lists from the Members, Classes, and Trainers folders
"""

# Import required functions
from Members.member_listings import members
from Classes.class_listings import fitness_classes
from Trainers.trainer_listings import trainers

# Provide a brief report if asked
def show_summary_report():
    print('\n=== Summary Report ===')
    total_members = len(members)
    active_members = sum(1 for m in members if m['active'])
    total_balance = sum(m['balance'] for m in members)

    print(f'Total members: {total_members}')
    print(f'Active members: {active_members}')
    print(f'Total outstanding balance: ${total_balance:.2f}')

    print('\nClasses:')
    for c in fitness_classes:
        print(
            f'- {c['name']} ({c['difficulty']}): '
            f'{len(c['enrolled_ids'])}/{c['capacity']} enrolled'
        )

    print('\nTrainers:')
    for t in trainers:
        print(f'- {t['name']} ({t['specialty']})')

    print()
