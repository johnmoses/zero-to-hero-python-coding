"""
Which Python am I running, and am I inside a virtual environment?
"""
import sys
import platform

print('Python version:', platform.python_version())
print('Executable:    ', sys.executable)
print('sys.prefix:    ', sys.prefix)
print('Base prefix:   ', sys.base_prefix)

in_venv = sys.prefix != sys.base_prefix
print('In a virtual environment:', in_venv)
if not in_venv:
    print('Tip: create one with "python3 -m venv .venv" and activate it.')

print('\nWhere Python looks for modules (sys.path):')
for p in sys.path:
    print('  ', p)
