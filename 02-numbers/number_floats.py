"""
Floating point: why 0.1 + 0.2 is not 0.3
"""
import math
import struct
from decimal import Decimal
from fractions import Fraction

# The famous surprise
print('0.1 + 0.2        =', 0.1 + 0.2)
print('0.1 + 0.2 == 0.3 :', 0.1 + 0.2 == 0.3)

# What is really stored for 0.1 (exact value of the nearest double)
print('0.1 stored as    :', Decimal(0.1))

# Compare with a tolerance
print('math.isclose     :', math.isclose(0.1 + 0.2, 0.3))

# Look at the 64 bits: sign | exponent | fraction
def float_bits(x):
    raw = struct.unpack('>Q', struct.pack('>d', x))[0]
    b = format(raw, '064b')
    return f'{b[0]} | {b[1:12]} | {b[12:]}'

for value in (1.0, 0.5, 0.1, -2.0):
    print(f'{value:>5}: {float_bits(value)}')

# Accumulating error
total = 0.0
for _ in range(10):
    total += 0.1
print('0.1 added 10 times:', total, '| == 1.0:', total == 1.0)
print('math.fsum         :', math.fsum([0.1] * 10))

# Large numbers lose whole-number precision above 2**53
limit = 2 ** 53
print('2**53          :', float(limit))
print('2**53 + 1      :', float(limit + 1), '(the +1 is lost)')
print('int version    :', limit + 1)

# Small + large
print('1e16 + 1 - 1e16 =', (1e16 + 1) - 1e16)

# Special values
inf = float('inf')
nan = float('nan')
print('inf + 1:', inf + 1, '| nan == nan:', nan == nan, '| isnan:', math.isnan(nan))
print('float limits: max', 1.7976931348623157e308, '| 1e308 * 10 =', 1e308 * 10)

# Exact alternatives
print('Decimal  :', Decimal('0.1') + Decimal('0.2'))
print('Decimal from float (inherits the error):', Decimal(0.1) + Decimal(0.2))
print('Fraction :', Fraction(1, 10) + Fraction(2, 10), '==', Fraction(3, 10))

# Money: floats drift, whole cents as ints do not
print('1.10 + 2.20 as float :', 1.10 + 2.20)
print('110 + 220 cents      :', (110 + 220) / 100)
print('Decimal              :', Decimal('1.10') + Decimal('2.20'))
