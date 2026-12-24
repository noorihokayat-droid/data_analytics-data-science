# session - 9 :

# Task - 1 : Create 'tiffin_functions.ipynb' and define delivery_charge(distance_km, base=20, per_km=6): up to 2 km costs base, and beyond that it adds per_km for every extra km. Test delivery_charge(1.5) = 20, delivery_charge(5) = 38, delivery_charge(5, per_km=8) = 44 and delivery_charge(distance_km=10, base=30) = 78, printing each result. Hint: Keyword arguments let you skip the middle default.

def delivery_charge(distance_km, base=20, per_km=6):

    if distance_km <= 2:
        return base

    else:
        return base + (distance_km - 2) * per_km


print(delivery_charge(1.5))
print(delivery_charge(5))
print(delivery_charge(5, per_km=8))
print(delivery_charge(distance_km=10, base=30))

# Task - 2 : Define weekly_summary(days, orders) that returns three values: total orders, average rounded to 2 decimals, and the busiest day's name. Call it with days ['Mon' to 'Sun'] and orders [30, 40, 35, 50, 45, 60, 25], and unpack the result into three variables; it must give 285, 40.71 and 'Sat'. Call it again with a 3-day list of your own. Constraint: Do not use lambda, recursion or files yet.

def weekly_summary(days, orders):

    total = sum(orders)

    average = round(total / len(orders), 2)

    busiest_index = orders.index(max(orders))

    busiest_day = days[busiest_index]

    return total, average, busiest_day


days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']

orders = [30, 40, 35, 50, 45, 60, 25]


total_orders, average_orders, busiest_day = weekly_summary(days, orders)

print(total_orders, average_orders, busiest_day)


# Testing with 3 days

short_days = ['Mon', 'Tue', 'Wed']
short_orders = [10, 20, 15]

short_total, short_average, short_busiest = weekly_summary(short_days, short_orders)

print(short_total, short_average, short_busiest)

# Task - 3 : Finish by defining tiffin_report(days, orders, price=80, discount_rate=0.0) that calls weekly_summary() and delivery_charge(5) and prints revenue after discount and total delivery fees (orders times the charge for 5 km). Defaults must print revenue 22800.0 and fees 10830; discount_rate=0.1 must print 20520.0. Export the notebook as 'tiffin_functions.py' and submit both files

def tiffin_report(days, orders, price=80, discount_rate=0.0):

    total, average, busiest = weekly_summary(days, orders)

    charge = delivery_charge(5)

    revenue = float(total * price * (1 - discount_rate))

    fees = total * charge

    print("Revenue after discount:", revenue)

    print("Total delivery fees:", fees)


print("Default report:")
tiffin_report(days, orders)

print("10% discount report:")
tiffin_report(days, orders, discount_rate=0.1)

# output :

# 20
# 38
# 44
# 78
# 285 40.71 Sat
# 45 15.0 Tue
# Default report:
# Revenue after discount: 22800.0
# Total delivery fees: 10830
# 10% discount report:
# Revenue after discount: 20520.0
# Total delivery fees: 10830
