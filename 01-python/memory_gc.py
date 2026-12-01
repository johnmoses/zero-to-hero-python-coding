"""
Reference counting and garbage collection
"""
import gc
import sys
import weakref

# Reference count: getrefcount reports 1 extra for its own argument
data = [1, 2, 3]
print('refs:', sys.getrefcount(data) - 1)
alias = data
print('refs after alias:', sys.getrefcount(data) - 1)
container = [data]
print('refs after storing in list:', sys.getrefcount(data) - 1)
del alias
print('refs after del alias:', sys.getrefcount(data) - 1)

# When the count reaches 0, the object is freed immediately.
class Resource:
    def __init__(self, name):
        self.name = name
    def __del__(self):
        print(f'{self.name} freed')

r = Resource('r1')
print('deleting the only name...')
del r                      # prints "r1 freed"

# del removes the NAME, not the object
r2 = Resource('r2')
r3 = r2
del r2
print('r2 name deleted, object still alive via r3')
del r3                     # now freed

# weakref observes an object without keeping it alive
obj = Resource('r4')
ref = weakref.ref(obj)
print('alive:', ref() is not None)
del obj
print('alive:', ref() is not None)

# Reference cycle: counts never reach 0, so the cycle collector is needed
class Node:
    def __init__(self, name):
        self.name = name
        self.other = None
    def __del__(self):
        print(f'{self.name} freed')

a = Node('a')
b = Node('b')
a.other = b
b.other = a
del a, b
print('names deleted, cycle still in memory')
print('collected objects:', gc.collect())   # a and b freed here

# Locals disappear when the function returns
def make():
    temp = Resource('temp')
    print('inside function')

make()                     # "temp freed" printed on return
print('after function')
