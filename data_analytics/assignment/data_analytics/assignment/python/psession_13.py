# session - 13 :

# Task - 1:Create 'society_recursion.ipynb' with society_units = [[120, 135, 98], [210, [75, 80], 60], [150, [[40, 45], 30]]], the monthly electricity units of flats in a fictional housing society's three wings, with some flats grouped in sub-lists. Write a recursive total_units(block) using isinstance(item, list). It must return 1043 for the whole society and 353, 425 and 265 for the wings. Hint: A number is the base case; a list calls total_units on each of its items.
society_units = [
    [120, 135, 98],
    [210, [75, 80], 60],
    [150, [[40, 45], 30]]
]

def total_units(block):

    total = 0

    for item in block:

        if isinstance(item, list):
            total += total_units(item)

        else:
            total += item

    return total


print("Society Total:", total_units(society_units))

print("Wing 1:", total_units(society_units[0]))
print("Wing 2:", total_units(society_units[1]))
print("Wing 3:", total_units(society_units[2]))

# Task - 2:Write a recursive nesting_depth(block, level=1) that returns the deepest nesting level of society_units (it must return 4, and 1 for [120, 135, 98]). Add a print at the start of every call that indents 4 spaces per level and shows the block, so the call stack is visible in the output. Run it on the whole society and keep the trace visible in the notebook
def nesting_depth(block, level=1):

    print(" " * (level * 4) + str(block))

    if not isinstance(block, list):
        return level - 1

    deepest = level

    for item in block:

        if isinstance(item, list):

            depth = nesting_depth(item, level + 1)

            if depth > deepest:
                deepest = depth

    return deepest


print("Society Depth:", nesting_depth(society_units))

print("Simple Wing Depth:", nesting_depth([120, 135, 98]))

# Task - 3 : Finish with a scope demo: set a global RATE_PER_UNIT = 7 and write bill_for_wing(block) that uses a local wing_bill and increments a global counter bills_generated with the global keyword. Call it for the three wings; bills must be 2471, 2975 and 1855 (total 7301) and the counter must end at 3. In the last cell, print wing_bill outside the function so the NameError stays visible. Submit the notebook.

RATE_PER_UNIT = 7

bills_generated = 0


def bill_for_wing(block):

    global bills_generated

    wing_bill = total_units(block) * RATE_PER_UNIT

    bills_generated += 1

    return wing_bill


bill1 = bill_for_wing(society_units[0])
bill2 = bill_for_wing(society_units[1])
bill3 = bill_for_wing(society_units[2])

print("Wing 1 Bill:", bill1)
print("Wing 2 Bill:", bill2)
print("Wing 3 Bill:", bill3)

print("Total Bill:", bill1 + bill2 + bill3)

print("Bills Generated:", bills_generated)

# error :
print(wing_bill)     

# print(wing_bill)
#           ^^^^^^^^^
# NameError: name 'wing_bill' is not defined

# output : 
# Society Total: 1043
# Wing 1: 353
# Wing 2: 425
# Wing 3: 265
#     [[120, 135, 98], [210, [75, 80], 60], [150, [[40, 45], 30]]]
#         [120, 135, 98]
#         [210, [75, 80], 60]
#             [75, 80]
#         [150, [[40, 45], 30]]
#             [[40, 45], 30]
#                 [40, 45]
# Society Depth: 4
#     [120, 135, 98]
# Simple Wing Depth: 1
# Wing 1 Bill: 2471
# Wing 2 Bill: 2975
# Wing 3 Bill: 1855
# Total Bill: 7301
# Bills Generated: 3