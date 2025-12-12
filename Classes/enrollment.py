"""
enrollment.py
-------------
Functions for adding to and searching current fitness class rosters
Both functions require an ID of some kind (member/class)
Add enrollment function adds charges to member accounts and uses billing discounts as necessary
Imports from input_util to read integer inputs, class_listings for current class data, and member_listings
for current member data
"""

# Import required functions
from input_util import read_int
from class_listings import list_classes, find_class_by_id
from Members.member_listings import list_members, find_member_by_id

# Add a new class member to a roster
def enroll_member_in_class():
    print('\n=== Enroll Member in Class ===')
    list_members(show_details=False)
    mid = read_int('Enter member id: ')
    member = find_member_by_id(mid)
    if member is None:
        print('Member not found.')
        return
    if not member['active']:
        print('Cannot enroll an inactive member.')
        return

    list_classes(show_enrollment=False)
    cid = read_int('Enter class id: ')
    fclass = find_class_by_id(cid)
    if fclass is None:
        print('Class not found.')
        return

    if len(fclass['enrolled_ids']) >= fclass['capacity']:
        print('Class is full.')
        return

    if mid in fclass['enrolled_ids']:
        print('Member is already enrolled in this class.')
        return

    fclass['enrolled_ids'].append(mid)
    print(f'Enrolled {member['name']} in {fclass['name']}.')

    # Add charge with manual discount rules (good refactor target)
    base_fee = 10.0
    if member['membership_type'] == 'student':
        discounted_fee = base_fee * 0.5
    elif member['membership_type'] == 'faculty':
        discounted_fee = base_fee * 0.75
    else:
        discounted_fee = base_fee
    member['balance'] += discounted_fee
    print(
        f'Charged ${discounted_fee:.2f} for class (base ${base_fee:.2f}, '
        f'type: {member['membership_type']}).'
    )

# List all people currently enrolled in a class
def list_class_roster():
    print('\n=== Class Roster ===')
    list_classes(show_enrollment=False)
    cid = read_int('Enter class id: ')
    fclass = find_class_by_id(cid)
    if fclass is None:
        print('Class not found.')
        return

    print(f'\nRoster for {fclass['name']}:')
    if not fclass['enrolled_ids']:
        print('No members enrolled.')
        return

    for mid in fclass['enrolled_ids']:
        m = find_member_by_id(mid)
        if m:
            print(f'- {m['name']} ({m['membership_type']})')
