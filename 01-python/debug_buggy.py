"""
Find the bugs
This script has three bugs. Run it, compare with the expected output,
and use print(), assert or breakpoint() to find each one.
Expected output:
    average: 20.0
    evens: [2, 4, 6]
    longest: banana
"""

def average(numbers):
    total = 0
    for n in numbers:
        total += n
    return total / (len(numbers) + 1)          # bug 1

def keep_evens(numbers):
    for n in numbers:                          # bug 2: changing a list while looping
        if n % 2 != 0:
            numbers.remove(n)
    return numbers

def longest(words):
    best = ''
    for w in words:
        if len(w) > len(best):
            best = w
    return best

print('average:', average([10, 20, 30]))
print('evens:', keep_evens([1, 3, 5, 2, 4, 6]))
print('longest:', longest(['fig', 'apple', 'banana', 'kiwi']))

# Bug 3 is hidden. Fix bug 1, then uncomment this and see what happens.
# assert average([]) == 0, 'average of nothing should be 0'
