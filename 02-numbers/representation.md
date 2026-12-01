# How Computers Store Numbers
Hardware only has bits. Everything else is an agreement about how to read them. This lesson explains the agreements for integers and decimals, and the surprises they cause.

## 1. Integers in fixed-width hardware (C++)
A C++ `int` is usually 32 bits, so it holds 2^32 = 4,294,967,296 different patterns.
- **unsigned**: 0 to 4,294,967,295
- **signed**: -2,147,483,648 to 2,147,483,647

Going past the limit is **overflow**. For unsigned types C++ wraps around. For signed types it is undefined behaviour (the compiler may do anything).

### Two's complement (how negatives are stored)
The leftmost bit has a negative weight. In 8 bits:
```
bit weight:  -128  64  32  16  8  4  2  1
  5   =        0    0   0   0  0  1  0  1
 -5   =        1    1   1   1  1  0  1  1   (-128 + 64+32+16+8 + 2+1 = -5)
```
To negate: flip every bit, then add 1. This makes addition work the same for positive and negative numbers, so the hardware needs only one adder.

## 2. Integers in Python
Python `int` has **no fixed size**. It stores as many digits as needed (the size grows with the value, see `memory_size.py`), so it never overflows. The cost is speed and memory: each int is a full object.
- `2**1000` just works.
- To imitate C++ behaviour, mask the bits: `n & 0xFFFFFFFF`, or use `ctypes.c_int32`.
- `n.bit_length()` tells you how many bits a value needs.

See `number_integers.py`.

## 3. Decimals and floating point
Computers store fractions in binary **floating point** (IEEE 754). A 64-bit `float` (C++ `double`) is split into:
```
1 bit sign | 11 bits exponent | 52 bits fraction (mantissa)
value = (-1)^sign x 1.fraction x 2^(exponent - 1023)
```
Just as 1/3 cannot be written exactly in decimal (0.333...), **1/10 cannot be written exactly in binary** (0.0001100110011...). The computer stores the nearest value it can.
```py
>>> 0.1 + 0.2
0.30000000000000004
>>> 0.1 + 0.2 == 0.3
False
```
This is not a Python bug. C++, Java and JavaScript behave the same.

### Rules of thumb
- Never compare floats with `==`. Use `math.isclose(a, b)`.
- Floats have about 15-17 significant decimal digits. Above 2^53 they cannot represent every integer.
- Adding a very small number to a very large one can lose the small one.
- For money use `decimal.Decimal` (or whole cents as `int`). For exact fractions use `fractions.Fraction`.
- Special values exist: `inf`, `-inf` and `nan`. `nan != nan`.

See `number_floats.py`.

## 4. Comparison table
| | C++ | Python |
|---|---|---|
| Integer size | Fixed (8/16/32/64 bits) | Unlimited |
| Overflow | Wraps or undefined | Cannot happen |
| Decimal numbers | `float` (32 bit), `double` (64 bit) | `float` (64 bit, same as `double`) |
| Exact decimals | Libraries | `decimal.Decimal` |

## Key takeaways
1. Bits mean nothing without a rule for reading them.
2. Negative integers use two's complement.
3. Python ints never overflow, C++ ints do.
4. Most decimals are stored approximately. Compare with `math.isclose`, and use `Decimal` for money.

## Exercises
1. What are the 8-bit two's complement patterns of 1, -1 and -128? Check with `format(n & 0xFF, '08b')`.
2. Add `0.1` ten times in a loop. Is the result `1.0`? Try `math.fsum`.
3. Find the smallest integer `n` where `float(n) + 1 == float(n)`. How does it relate to 2^53?
4. Compute `0.1 + 0.2` with `Decimal('0.1') + Decimal('0.2')`. Then with `Decimal(0.1) + Decimal(0.2)`. Why do they differ?
