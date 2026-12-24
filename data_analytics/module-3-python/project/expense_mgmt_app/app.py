import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import openpyxl
import statistics

#create a dataframe of excel file
df = pd.read_excel(r"E:\tops\data_analytics\module-3-python\project\expense_mgmt_app\ex1.xlsx", engine='openpyxl')
print(df)

# calculate all data of excel file

print("Maximum expense: ", df['TOTAL'].max())
print("Minimum expense: ", df['TOTAL'].min())
print("Average expense: ", df['TOTAL'].mean())
print("mode expense: ", statistics.mode(df['TOTAL']))
print("Median expense: ", df['TOTAL'].median())
print("total expense: ", df['TOTAL'].sum())

# categories wise expense calculation
category_wise_expense = df.groupby('CATEGORY')['TOTAL'].sum()
print("Category wise expense: ")
print(category_wise_expense)