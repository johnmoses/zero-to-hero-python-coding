"""
How much memory do Python objects use?
C++ comparison: sizeof(int) = 4, sizeof(double) = 8, sizeof(char) = 1
"""
import sys

print('int 0:        ', sys.getsizeof(0), 'bytes')
print('int 10:       ', sys.getsizeof(10), 'bytes')
print('int 2**100:   ', sys.getsizeof(2**100), 'bytes')   # grows with value
print('float:        ', sys.getsizeof(1.5), 'bytes')
print('bool:         ', sys.getsizeof(True), 'bytes')
print('empty str:    ', sys.getsizeof(''), 'bytes')
print('str "hello":  ', sys.getsizeof('hello'), 'bytes')
print('empty list:   ', sys.getsizeof([]), 'bytes')
print('empty dict:   ', sys.getsizeof({}), 'bytes')

# A list stores references (8 bytes each on 64-bit), not the values themselves
for n in (0, 1, 2, 5, 10, 20):
    print(f'list of {n:>2} items:', sys.getsizeof(list(range(n))), 'bytes (container only)')

# getsizeof is shallow: it does not include the items
nested = [[1, 2, 3], [4, 5, 6]]
print('outer list:', sys.getsizeof(nested))
print('outer + inner:', sys.getsizeof(nested) + sum(sys.getsizeof(i) for i in nested))

# Compact typed storage: array module stores raw values like a C array
from array import array
as_list = list(range(1000))
as_array = array('i', range(1000))   # 'i' = C int, 4 bytes
print('list of 1000 ints (container):', sys.getsizeof(as_list))
print('array of 1000 ints:           ', sys.getsizeof(as_array))
