"""
trainer_listings.py
-------------------
Holds the list and function for all current trainers
Can do broad (list_trainers) and narrow (find_trainer_by_id) searches in trainers list
Contains trainers list from "global" section of fitness_center.py (best location for data list)
"""

trainers = []  # list of dicts: {id, name, specialty, schedule}

# Broad listing of current trainers (all trainers)
def list_trainers(show_schedule=True):
    print('\n=== Trainers ===')
    if not trainers:
        print('No trainers found.')
    for t in trainers:
        if show_schedule:
            schedule_str = ', '.join(t['schedule']) if t['schedule'] else 'No availability'
            print(
                f'[{t['id']}] {t['name']} - {t['specialty']} '
                f'(Schedule: {schedule_str})'
            )
        else:
            print(f'[{t['id']}] {t['name']}')
    print()

# Narrow listing of current members (specific trainers, requires ID)
def find_trainer_by_id(trainer_id):
    for t in trainers:
        if t['id'] == trainer_id:
            return t
    return None
