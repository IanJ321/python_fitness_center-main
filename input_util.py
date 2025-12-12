"""
input_util.py
-------------
Contains input utilities used by various classes in the program
Designed to read integer input, prevent empty input, and print information in sections
"""

# Read integers from user input (for listing IDs, selecting menu choices,...)
def read_int(prompt, min_value=None, max_value=None):
    while True:
        try:
            value = int(input(prompt))
            if min_value is not None and value < min_value:
                print(f'Please enter a value >= {min_value}')
                continue
            if max_value is not None and value > max_value:
                print(f'Please enter a value <= {max_value}')
                continue
            return value
        except ValueError:
            print('Please enter a valid integer.')

# Respond to blank input without crashing
def read_nonempty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print('Input cannot be empty.')

# Require user input to continue listing information
def pause():
    input('\nPress Enter to continue...')
