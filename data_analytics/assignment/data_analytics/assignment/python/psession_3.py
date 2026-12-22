# sesssion - 3 :

# Task - 1 : Create 'bike_types.ipynb' and store a used two-wheeler dealer's quotation as strings: price_text = '48500', accessories_text = '1250.50', insurance_text = '3299.50', rto_text = '1800', km_text = '32000' and owner_count_text = '2'. Convert the four money values to float and km and owners to int, print each value with its type() before and after conversion, and print the on-road total rounded to 2 decimals. It must show 54850.0.

price_text = '48500'
accessories_text = '1250.50'
insurance_text = '3299.50'
rto_text = '1800'
km_text = '32000'
owner_count_text = '2'

print("Before Conversion")

print(price_text, type(price_text))
print(accessories_text, type(accessories_text))
print(insurance_text, type(insurance_text))
print(rto_text, type(rto_text))
print(km_text, type(km_text))
print(owner_count_text, type(owner_count_text))

# output : 

# Before Conversion
# 48500 <class 'str'>
# 1250.50 <class 'str'>
# 3299.50 <class 'str'>
# 1800 <class 'str'>
# 32000 <class 'str'>
# 2 <class 'str'>

# task - 2 : Add a hand-over checklist to 'bike_types.ipynb': the strings are '1' (rc_book), '0' (puc_certificate) and '1' (service_history). Create flags with bool(int(...)), print bool('0') next to bool(int('0')) so both results are visible, and print lines such as 'rc_book: 1 -> True' built with str() and +. Constraint: Do not use f-strings or string methods; they are taught in the next session.

price = float(price_text)
accessories = float(accessories_text)
insurance = float(insurance_text)
rto = float(rto_text)

km = int(km_text)
owner_count = int(owner_count_text)

print("After Conversion")

print(price, type(price))
print(accessories, type(accessories))
print(insurance, type(insurance))
print(rto, type(rto))
print(km, type(km))
print(owner_count, type(owner_count))

on_road_total = round(price + accessories + insurance + rto, 2)

print("On Road Total:", on_road_total)

# output :-

# After Conversion
# 48500.0 <class 'float'>
# 1250.5 <class 'float'>
# 3299.5 <class 'float'>
# 1800.0 <class 'float'>
# 32000 <class 'int'>
# 2 <class 'int'>
# On Road Total: 54850.0

rc_book = '1'
puc_certificate = '0'
service_history = '1'

rc_book_flag = bool(int(rc_book))
puc_certificate_flag = bool(int(puc_certificate))
service_history_flag = bool(int(service_history))

print(bool('0'))
print(bool(int('0')))

print("rc_book: " + str(rc_book) + " -> " + str(rc_book_flag))

print("puc_certificate: " + str(puc_certificate) + " -> " + str(puc_certificate_flag))

print("service_history: " + str(service_history) + " -> " + str(service_history_flag))

# output :
# True
# False
# rc_book: 1 -> True
# puc_certificate: 0 -> False
# service_history: 1 -> True

# Task - 3 : Create 'syntax_checks.ipynb' with three cells that fail on purpose: an IndentationError (a two-line cell where the second print line has four extra spaces), a NameError (the misspelled variable Notebook_qty) and a SyntaxError (a variable named class). Below each failing cell, add a corrected cell using your stationery bill values. Submit with the three error outputs visible. Hint: Run the failing cells one by one, because Run All stops at the first error.

# Print Quotation

print("USED TWO-WHEELER QUOTATION")

print("Bike Price: " + str(price))
print("Accessories: " + str(accessories))
print("Insurance: " + str(insurance))
print("RTO: " + str(rto))

print("Total: " + str(round(price + accessories + insurance + rto, 2)))

# output :
# USED TWO-WHEELER QUOTATION
# Bike Price: 48500.0
# Accessories: 1250.5
# Insurance: 3299.5
# RTO: 1800.0
# Total: 54850.0

# Print Types of Quotation Variables
print("Price:", type(price))
print("Accessories:", type(accessories))
print("Insurance:", type(insurance))
print("RTO:", type(rto))

# output :
# Price: <class 'float'>
# Accessories: <class 'float'>
# Insurance: <class 'float'>
# RTO: <class 'float'>