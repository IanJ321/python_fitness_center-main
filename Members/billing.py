"""
billing.py
----------
Holds information for billing members (charges and payments)
Displays billing info in print statements and uses input functions to check IDs and make payments
Imports from input_util to read integers and from member_listings to check current member billing info
"""

# Import required functions
from input_util import read_int
from member_listings import list_members, find_member_by_id

# Add charges to an existing member's balance
def add_charge_to_member():
    print('\n=== Add Charge to Member ===')
    list_members(show_details=False)
    mid = read_int('Enter member id to charge: ')
    member = find_member_by_id(mid)
    if member is None:
        print('Member not found.')
        return
    try:
        amount = float(input('Charge amount: $'))
    except ValueError:
        print('Invalid amount.')
        return
    member['balance'] += amount
    print(f"Added ${amount:.2f} to {member['name/']}/'s balance.")

# Satisfy any outstanding charges on member accounts
def apply_payment_from_member():
    print('\n=== Record Payment ===')
    list_members(show_details=False)
    mid = read_int('Enter member id: ')
    member = find_member_by_id(mid)
    if member is None:
        print('Member not found.')
        return
    try:
        amount = float(input('Payment amount: $'))
    except ValueError:
        print('Invalid amount.')
        return
    member['balance'] -= amount
    print(f'Recorded payment of ${amount:.2f} from {member['name']}.')
