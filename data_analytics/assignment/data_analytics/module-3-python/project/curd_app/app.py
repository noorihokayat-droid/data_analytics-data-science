#import matplotlib.pyplot as plt
#import pandas as pd
#import numpy as np
#import openpyxl
import mysql.connector
from mysql.connector import Error
#create a database connection
try:
    conn=mysql.connector.connect(
        host='127.0.0.1',
        port=3307,
        user='root',
        password='',
        database='crud_app_db'
    )
    if conn.is_connected():
        print("succesfull")

     #create a table in db user
        curr=conn.cursor()
        curr.execute("""
                create table IF NOT EXISTS users(
                uid INT PRIMARY KEY AUTO_INCREMENT,
                name varchar(255),
                age int,
                address text
                )
         """)
        conn.commit()
        print('table created')

        #insert data

        insertData=[
            (1,'jay',24,'rajkot'),
            (2,'noori',24,'rajkot'),
            (3,'kavish',21,'rajkot')
        ]

        curr.executemany("""
            insert ignore into users(uid,name,age,address) values(%s,%s,%s,%s)
            """,insertData)
        conn.commit()
        print('data successfully added')

except Error as e:
    print("error connections while database",e)