# session - 12 :

# task - 1 : Create 'upi_functional.ipynb' with a list txns of 10 fictional UPI transactions as dicts with id ('T001' to 'T010'), merchant, amount and status. Use amounts 120, 2500, 45, 18000, 760, 330, 5200, 90, 1499, 60, make T004 and T008 'FAILED' and the rest 'SUCCESS', and give merchants messy names like ' sharma chai ' and 'CITY MEDICAL'. Use sorted() with a lambda key to print the top 3 by amount: T004, T007, T002. Constraint: Do not use loops or comprehensions.
txns = [
    {'id':'T001', 'merchant':' sharma chai ', 'amount':120, 'status':'SUCCESS'},
    {'id':'T002', 'merchant':'CITY MEDICAL', 'amount':2500, 'status':'SUCCESS'},
    {'id':'T003', 'merchant':' local snacks ', 'amount':45, 'status':'SUCCESS'},
    {'id':'T004', 'merchant':'ELECTRONICS HUB', 'amount':18000, 'status':'FAILED'},
    {'id':'T005', 'merchant':' green grocery ', 'amount':760, 'status':'SUCCESS'},
    {'id':'T006', 'merchant':'FOOD CORNER', 'amount':330, 'status':'SUCCESS'},
    {'id':'T007', 'merchant':' royal fashions ', 'amount':5200, 'status':'SUCCESS'},
    {'id':'T008', 'merchant':'TAXI SERVICE', 'amount':90, 'status':'FAILED'},
    {'id':'T009', 'merchant':' book store ', 'amount':1499, 'status':'SUCCESS'},
    {'id':'T010', 'merchant':'JUICE SHOP', 'amount':60, 'status':'SUCCESS'}
]

top_3 = sorted(txns, key=lambda t: t['amount'], reverse=True)[:3]

print(top_3)

# task - 2 : In 'upi_functional.ipynb', use map() with a lambda to produce clean merchant names (strip() and title()), a second map() to add a 0.5% fee rounded to 2 decimals to every amount, and filter() with a lambda to keep only SUCCESS transactions of 500 or more. Wrap each result in list() and print it. The filtered list must hold 4 transactions: T002, T005, T007 and T009
clean_merchants = list(map(lambda t: t['merchant'].strip().title(), txns))

fees = list(map(lambda t: round(t['amount'] * 0.005, 2), txns))

filtered = list(filter(lambda t: t['status'] == 'SUCCESS' and t['amount'] >= 500, txns))

print("Clean Merchants:", clean_merchants)

print("Fees:", fees)

print("Filtered Transactions:", filtered)

# task - 3 : Finish by importing reduce from functools and using it to compute the total of SUCCESS amounts (10514) and the largest single SUCCESS amount (5200). Print both, plus the same total computed with sum() over a map(), to prove they match. Run Restart & Run All and submit the notebook. Constraint: Do not use loops or comprehensions anywhere in this notebook.

from functools import reduce

successful = list(filter(lambda t: t['status'] == 'SUCCESS', txns))

total_success = reduce(lambda total, t: total + t['amount'], successful, 0)

largest_success = reduce(lambda largest, t: max(largest, t['amount']), successful, 0)

total_with_sum = sum(map(lambda t: t['amount'], successful))

print("Total SUCCESS Amount:", total_success)

print("Largest SUCCESS Amount:", largest_success)

print("Total using sum(map()):", total_with_sum)

# output : 

# [{'id': 'T004', 'merchant': 'ELECTRONICS HUB', 'amount': 18000, 'status': 'FAILED'}, {'id': 'T007', 'merchant': ' royal fashions ', 'amount': 5200, 'status': 'SUCCESS'}, {'id': 'T002', 'merchant': 'CITY MEDICAL', 'amount': 2500, 'status': 'SUCCESS'}]
# Clean Merchants: ['Sharma Chai', 'City Medical', 'Local Snacks', 'Electronics Hub', 'Green Grocery', 'Food Corner', 'Royal Fashions', 'Taxi Service', 'Book Store', 'Juice Shop']
# Fees: [0.6, 12.5, 0.23, 90.0, 3.8, 1.65, 26.0, 0.45, 7.5, 0.3]
# Filtered Transactions: [{'id': 'T002', 'merchant': 'CITY MEDICAL', 'amount': 2500, 'status': 'SUCCESS'}, {'id': 'T005', 'merchant': ' green grocery ', 'amount': 760, 'status': 'SUCCESS'}, {'id': 'T007', 'merchant': ' royal fashions ', 'amount': 5200, 'status': 'SUCCESS'}, {'id': 'T009', 'merchant': ' book store ', 'amount': 1499, 'status': 'SUCCESS'}]
# Total SUCCESS Amount: 10514
# Largest SUCCESS Amount: 5200
# Total using sum(map()): 10514