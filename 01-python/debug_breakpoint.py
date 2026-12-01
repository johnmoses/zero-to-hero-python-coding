"""
Using the debugger
Run:           python debug_breakpoint.py
Skip pauses:   PYTHONBREAKPOINT=0 python debug_breakpoint.py

At the (Pdb) prompt try:  l   n   s   p total   w   c   q
"""

def running_total(prices, tax_rate):
    total = 0
    for price in prices:
        total += price
        breakpoint()                  # pauses here on every loop
    return total * (1 + tax_rate)

cart = [9.99, 4.50, 20.00]
print('Final:', round(running_total(cart, 0.1), 2))
