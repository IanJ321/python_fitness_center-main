"""
class_listings.py
-----------------
Lists all ongoing classes in the fitness center
Hosts the list_classes (broad search) and find_classes_by_id (narrow search) functions
Contains fitness_classes list from "global" section of fitness_center.py (best location for data list)
"""

fitness_classes = []  # list of dicts: {id, name, difficulty, capacity, enrolled_ids}

# Broad listing of classes
def list_classes(show_enrollment=True):
    print('\n=== Fitness Classes ===')
    if not fitness_classes:
        print('No classes found.')
    for c in fitness_classes:
        if show_enrollment:
            print(
                f'[{c['id']}] {c['name']} '
                f'({c['difficulty']}, capacity {c['capacity']}, '
                f'enrolled {len(c['enrolled_ids'])})'
            )
        else:
            print(f'[{c['id']}] {c['name']}')
    print()

# Narrow listing of classes (through ID)
def find_class_by_id(class_id):
    for c in fitness_classes:
        if c['id'] == class_id:
            return c
    return None

