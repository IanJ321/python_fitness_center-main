"""
change_members.py
-----------------
Functions to add or remove members in the fitness program
Imports from input_util to read integers from ID input and to prevent new members from being added without
proper naming information
Imports from member_listings to check members list and add/remove info
Contains next_member_id from "global" section of fitness_center.py (only class in program that requires it)
"""

# Import required functions
from input_util import read_int, read_nonempty
from member_listings import members, list_members, find_member_by_id

next_member_id = 1

# Add new members
def add_member():
    global next_member_id

    print('\n=== Add New Member ===')
    name = read_nonempty('Name: ')
    print('Membership types: student, faculty, community')
    membership_type = input('Membership type: ').strip().lower()
    if membership_type not in ('student', 'faculty', 'community'):
        print("Unknown membership type. Defaulting to 'community'.")
        membership_type = 'community'

    member = {
        'id': next_member_id,
        'name': name,
        'membership_type': membership_type,
        'active': True,
        'balance': 0.0,
    }
    members.append(member)
    print(f'Member added with id {next_member_id}')
    next_member_id += 1

# Remove existing members
def deactivate_member():
    print('\n=== Deactivate Member ===')
    list_members(show_details=False)
    mid = read_int('Enter member id to deactivate: ')
    member = find_member_by_id(mid)
    if member is None:
        print('Member not found.')
        return
    if not member['active']:
        print('Member is already inactive.')
        return
    member['active'] = False
    print(f'Member {member['name']} is now inactive.')
