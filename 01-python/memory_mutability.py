"""
Mutable vs immutable objects
"""
# Immutable: str. 'Changing' it creates a new object
s = 'hello'
print('before:', s, id(s))
s += ' world'
print('after: ', s, id(s))   # different id

# Immutable: tuple cannot be changed in place
t = (1, 2, 3)
try:
    t[0] = 99
except TypeError as e:
    print('TypeError:', e)

# Mutable: list changes in place, id stays the same
nums = [1, 2, 3]
print('before:', nums, id(nums))
nums.append(4)
print('after: ', nums, id(nums))   # same id

# Two names, one list: change through one, see it through the other
a = [1, 2, 3]
b = a
b.append(4)
print('a:', a)
print('b:', b)

# Mutable objects passed to functions can be modified by the function
def add_item(items):
    items.append('new')

shopping = ['milk']
add_item(shopping)
print('shopping:', shopping)

# Reassigning inside a function does NOT change the caller's object
def reassign(items):
    items = ['other']

reassign(shopping)
print('shopping:', shopping)

# Classic bug: mutable default argument is created once
def bad(item, items=[]):
    items.append(item)
    return items

print(bad(1))
print(bad(2))   # [1, 2], not [2]

def good(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items

print(good(1))
print(good(2))

# Classic bug: repeated references
grid = [[0] * 3] * 3          # three names for ONE inner list
grid[0][0] = 1
print('bad grid: ', grid)
grid = [[0] * 3 for _ in range(3)]
grid[0][0] = 1
print('good grid:', grid)
