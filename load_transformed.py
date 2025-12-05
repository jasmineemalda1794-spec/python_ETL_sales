import pandas as pd
import pymysql

def load_to_mysql(df):

    conn = pymysql.connect(
        host="localhost",
        user="root",
        password="jasmine@17",
        database="sales_db"
    )

    cursor = conn.cursor()

    query = """
        INSERT INTO sales 
        (order_id, product,category, price, quantity, region, order_date, total_amount,category_avg)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s,%s)
    """

    for _, row in df.iterrows():
        cursor.execute(query, (
            row['order_id'],
            row['product'],
            row['category'],
            row['price'],
            row['quantity'],
            row['region'],
            row['order_date'],
            row['total_amount'],
            row['category_avg']
        ))

    conn.commit()
    conn.close()

    print("Transformed data loaded successfully!")
