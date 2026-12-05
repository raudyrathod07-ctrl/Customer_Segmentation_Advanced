
import mysql.connector
import pandas as pd
from dotenv import load_dotenv
import os

load_dotenv()

def get_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "customer_segmentation")
    )

def load_customers():
    conn = get_connection()

    df = pd.read_sql(
        "SELECT * FROM customers",
        conn
    )

    conn.close()
    return df

def load_transactions():
    conn = get_connection()

    df = pd.read_sql(
        "SELECT * FROM transactions",
        conn
    )

    conn.close()
    return df

def add_customer(cid, name, email, city):
    conn = get_connection()
    cursor = conn.cursor()

    sql = """
    INSERT INTO customers
    (customer_id, name, email, city)
    VALUES (%s, %s, %s, %s)
    """

    cursor.execute(
        sql, (cid, name, email, city)
    )

    conn.commit()
    cursor.close()
    conn.close()

def add_transaction(cid, date, amount):
    conn = get_connection()
    cursor = conn.cursor()

    sql = """
    INSERT INTO transactions
    (customer_id, purchase_date, amount)
    VALUES (%s, %s, %s)
    """

    cursor.execute(
        sql, (cid, date, amount)
    )

    conn.commit()
    cursor.close()
    conn.close()
