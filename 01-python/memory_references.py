"""
Names, objects and references
"""
# A name is bound to an object
x = 10
print('x =', x, '| id:', id(x), '| type:', type(x))

# Assignment binds a second name to the SAME object
y = x
print('y is x:', y is x)
print('id(x) == id(y):', id(x) == id(y))

# Rebinding y does not affect x (ints are immutable)
y = 20
print('after y = 20 -> x:', x, ', y:', y)
print('y is x:', y is x)

# == compares values, 'is' compares identity
a = [1, 2, 3]
b = [1, 2, 3]
c = a
print('a == b:', a == b)   # True: same value
print('a is b:', a is b)   # False: two different objects
print('a is c:', a is c)   # True: same object

# Use 'is' only for None
value = None
print('value is None:', value is None)

# id() differs per object
print('id(a):', id(a))
print('id(b):', id(b))
print('id(c):', id(c))

# Small integer caching (CPython implementation detail, do not rely on it)
m = 256
n = 256
print('256 is 256:', m is n)
p = int('100000')
q = int('100000')
print('100000 is 100000:', p is q, '| equal:', p == q)
