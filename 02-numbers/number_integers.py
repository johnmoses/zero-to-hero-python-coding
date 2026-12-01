"""
Integers: fixed width (C++) versus unlimited (Python)
"""
import ctypes

# Python ints do not overflow
big = 2 ** 1000
print('2**1000 needs', big.bit_length(), 'bits')
print('digits in 2**1000:', len(str(big)))

# Limits of C++ int types, for comparison
print('int32 range :', -2**31, 'to', 2**31 - 1)
print('uint32 max  :', 2**32 - 1)
print('int64 range :', -2**63, 'to', 2**63 - 1)

# Imitate C++ wrap-around with ctypes (fixed-width C types)
x = 2 ** 31 - 1                       # largest int32
print('int32 max + 1 in Python:', x + 1)
print('int32 max + 1 in C (wraps):', ctypes.c_int32(x + 1).value)
print('uint8 255 + 1 in C (wraps):', ctypes.c_uint8(255 + 1).value)

# Two's complement: show negative numbers as bit patterns
def bits(n, width=8):
    """Show the two's complement pattern of n in `width` bits."""
    return format(n & (2 ** width - 1), f'0{width}b')

for n in (5, -5, 1, -1, 127, -128):
    print(f'{n:>5} in 8 bits: {bits(n)}')

# Negate by flipping the bits and adding 1
n = 5
flipped = ~n & 0xFF                   # flip all 8 bits
print('flip 5   :', format(flipped, '08b'))
print('add 1    :', format((flipped + 1) & 0xFF, '08b'), '= -5')

# Python's ~ works on its unlimited ints: ~n == -n - 1
print('~5 =', ~5, '| -5 - 1 =', -5 - 1)

# Reading a pattern back: 0b11111011 as unsigned is 251, as int8 is -5
print('unsigned:', 0b11111011, '| as int8:', ctypes.c_int8(0b11111011).value)

# Bytes needed
for n in (0, 255, 256, 65535, 65536):
    print(f'{n:>6} needs {max(1, n.bit_length())} bits -> {max(1, (n.bit_length() + 7) // 8)} byte(s)')
