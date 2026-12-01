"""
Reading tracebacks
Each case is caught so the script runs to the end. Remove the try/except
around one case to see the full traceback Python prints.
"""
import traceback

def average(numbers):
    total = sum(numbers)
    return total / len(numbers)

def first_word(text):
    return text.split()[0]

cases = [
    ('ZeroDivisionError', lambda: average([])),
    ('IndexError',        lambda: first_word('')),
    ('TypeError',         lambda: 'age: ' + 30),
    ('ValueError',        lambda: int('abc')),
    ('KeyError',          lambda: {'a': 1}['b']),
    ('AttributeError',    lambda: None.upper()),
    ('NameError',         lambda: undefined_name),
]

for label, case in cases:
    print(f'--- {label}')
    try:
        case()
    except Exception as e:
        print('Type:   ', type(e).__name__)
        print('Message:', e)
        # The last frame of the traceback is where it happened
        print('Where:  ', traceback.extract_tb(e.__traceback__)[-1].name)

# Full traceback text, as Python would print it
print('\n--- Full traceback')
try:
    average([])
except ZeroDivisionError:
    traceback.print_exc()
