"""
Assignment, shallow copy and deep copy
"""
import copy

original = [[1, 2], [3, 4]]

same = original                   # same object
shallow = original.copy()         # new outer list, same inner lists
deep = copy.deepcopy(original)    # everything duplicated

print('same is original:   ', same is original)
print('shallow is original:', shallow is original)
print('shallow[0] is original[0]:', shallow[0] is original[0])
print('deep[0] is original[0]:   ', deep[0] is original[0])

# Change an inner list
original[0].append(99)
print('original:', original)
print('same:    ', same)      # sees change
print('shallow: ', shallow)   # sees change (shared inner list)
print('deep:    ', deep)      # unaffected

# Change the outer list only
original.append([5, 6])
print('original:', original)
print('shallow: ', shallow)   # unaffected: it has its own outer list
