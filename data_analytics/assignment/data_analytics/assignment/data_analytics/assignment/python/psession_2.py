# session - 2 : 

#task - 1 :- Create 'stationery_bill.py' for a fictional stationery shop whose name you invent. Start with a multiline comment holding your name and today's date, then define snake_case variables notebook_qty = 5, notebook_rate = 62, pen_box_qty = 2, pen_box_rate = 148, file_qty = 1 and file_rate = 165. Print each item's amount with a one-line comment above each print. Run it from the terminal; the amounts must be 310, 296 and 165.

"""
Name : Noori
date : 22 december 2026
"""

shop_name="Noori Stationery Shop"

notebook_qty=5
notebook_rate=62

pen_box_qty=2
pen_box_rate=148

file_qty=1
file_rate=165

print(shop_name)

#calculate notebook amount
print("Total Notebook amount:",notebook_qty*notebook_rate)

#calculate pen box amount
print("total amount of pen box is :",pen_box_qty*pen_box_rate)

#calculate file amount
print("total amount of file :",file_qty*file_rate)

#-----------------------------------------------------------------------------------------------------------------------------------------------------

# Task - 2 : Extend 'stationery_bill.py' with variables subtotal, discount_rate = 0.05, discount_amount, gst_rate = 0.05 (charged on the discounted amount) and final_bill, and print each. Then re-assign notebook_rate to 64 and print final_bill again (about 769.07 before, about 779.05 after). Re-assign bill_status from 0 to 'PAID' to see dynamic typing. Constraint: Do not use type(), casting or f-strings yet.

#calculate a total amount of all product :
subtotal=(notebook_qty*notebook_rate)+(pen_box_qty*pen_box_rate)+(file_qty*file_rate)
print("sub total of all product is : ",subtotal)

#discount amount :
discount_rate=0.05
discount_ammount=subtotal*discount_rate
print("Discount Amount:",discount_ammount)

#calculate GST rate on Discount ammount :
gst_rate=0.05
gst_amount=(subtotal-discount_ammount)*gst_rate
print("Gst amount is=",gst_amount)

# final bill calculation
final_bill=(subtotal-discount_ammount)+gst_amount
print("customer final bill is = ",final_bill)

#-----------------------------------------------------------------------------------------------------------------------------------------------------

# task - 3 : Create 'syntax_checks.ipynb' with three cells that fail on purpose: an IndentationError (a two-line cell where the second print line has four extra spaces), a NameError (the misspelled variable Notebook_qty) and a SyntaxError (a variable named class). Below each failing cell, add a corrected cell using your stationery bill values. Submit with the three error outputs visible. Hint: Run the failing cells one by one, because Run All stops at the first error.

# error-1:
#print("Notebook Amount:", 5 * 62)
 #   print("Pen Box Amount:", 2 * 148)

#  Cell In[1], line 2
#     print("Pen Box Amount:", 2 * 148)
#     ^
# IndentationError: unexpected indent

#solution :-

# print("Notebook Amount:", 5 * 62)
# print("Pen Box Amount:", 2 * 148)

#output:-

# Notebook Amount: 310
# Pen Box Amount: 296

# error - 2:
# notebook_qty = 5
# print(Notebook_qty)

# ---------------------------------------------------------------------------
# NameError                                 Traceback (most recent call last)
# Cell In[3], line 3
#       1 notebook_qty = 5
#       2 
# ----> 3 print(Notebook_qty)

# NameError: name 'Notebook_qty' is not defined

# solution :

# notebook_qty = 5
# notebook_rate = 62

# print("Notebook Amount:", notebook_qty * notebook_rate)

#output:-
# Notebook Amount: 310

#error-3:
# class = 165
# print(class)

# Cell In[5], line 1
#     class = 165
#           ^
# SyntaxError: invalid syntax

#solution :
# ile_rate = 165
# file_qty = 1
# print("File Amount:", file_qty * file_rate)

#output:-
# File Amount: 165

# Noori Stationery Shop
# Total Notebook amount: 310
# total amount of pen box is : 296
# total amount of file : 165
# sub total of all product is :  771
# Discount Amount: 38.550000000000004
# Gst amount is= 36.6225
# customer final bill is =  769.0725