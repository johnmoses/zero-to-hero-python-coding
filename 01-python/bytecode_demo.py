"""
Looking at the bytecode Python compiles your code to
The exact instruction names depend on your Python version.
"""
import dis
import sys
import timeit

print('Python', sys.version.split()[0], '\n')

def add(a, b):
    return a + b

print('--- add(a, b)')
dis.dis(add)

def count_up(n):
    total = 0
    for i in range(n):
        total += i
    return total

print('\n--- count_up(n): look for the jump back to the loop start')
dis.dis(count_up)

# Python compiles text to a code object. We can do it by hand.
code = compile('x = 2 + 3 * 4', '<string>', 'exec')
print('\n--- compile("x = 2 + 3 * 4")')
dis.dis(code)
print('constants stored in the code object:', code.co_consts)   # 14 is already computed
print('names:', code.co_names)
print('raw bytecode bytes:', code.co_code)

# Types are checked at run time: the same bytecode adds different types
print('\nadd(1, 2)       ->', add(1, 2))
print('add(1.5, 2)     ->', add(1.5, 2))
print('add("a", "b")   ->', add('a', 'b'))
print('add([1], [2])   ->', add([1], [2]))

# The cost of doing the work in Python bytecode versus C
loop_time = timeit.timeit('t = 0\nfor i in range(100000): t += i', number=20)
sum_time = timeit.timeit('sum(range(100000))', number=20)
print(f'\nPython loop: {loop_time:.3f}s | built-in sum (C): {sum_time:.3f}s')
