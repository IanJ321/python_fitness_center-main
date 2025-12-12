"""
member_listings.py
------------------
Holds all information for current members
Shows info through broad (list_members) and narrow (find_member_by_id) functions
Contains members list from "global" section of fitness_center.py (best location for data list)
"""

members = []  # list of dicts: {id, name, membership_type, active, balance}

# Broad listing of all members (does not require special input)
def list_members(show_details=True):
    print('\n=== Members ===')
    if not members:
        print('No members found.')
    for m in members:
        if show_details:
            status = 'Active' if m['active'] else 'Inactive'
            print(
                f'[{m['id']}] {m['name']} ({m['membership_type']}, {status}) '
                f'Balance: ${m['balance']:.2f}'
            )
        else:
            print(f'[{m['id']}] {m['name']}')
    print()

# Narrow member listing (requires ID input)
def find_member_by_id(member_id):
    for m in members:
        if m['id'] == member_id:
            return m
    return None
