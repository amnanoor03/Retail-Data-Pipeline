import pandas as pd
import psycopg2

import os
from dotenv import load_dotenv

# This tells Python to look in the CURRENT folder for the .env file
load_dotenv(os.path.join(os.getcwd(), '.env'))


def run_retail_pipeline():
    print("Starting Retail Data Pipeline...")

    # This version handles extra spaces automatically
    df = pd.read_csv('raw_sales.csv', skipinitialspace=True)
    # Clean column names just in case there are hidden characters
    df.columns = df.columns.str.strip()

    # 2. TRANSFORM: Validation & Cleaning (The 'logic' on your resume!)
    # Fix 1: If customer_id is missing, label it as 'UNKNOWN_CUSTOMER'
    df['customer_id'] = df['customer_id'].fillna('UNKNOWN_CUSTOMER')

    # Fix 2: If amount is missing, fill it with the average price of other items
    avg_price = df['amount'].mean()
    df['amount'] = df['amount'].fillna(avg_price)

    print("Data cleaned: Missing values handled.")

    # 3. CONVERT TO PARQUET: High-performance format
    df.to_parquet('retail_data_final.parquet')
    print(" Created 'retail_data_final.parquet' (Optimized for Storage)")

    # 4. LOAD: Push the clean data to PostgreSQL
    try:
        conn = psycopg2.connect(
            dbname=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            host=os.getenv("DB_HOST"),
            port=os.getenv("DB_PORT")
        )
        cur = conn.cursor()

        # Loop through each row and insert it into our table
        for _, row in df.iterrows():
            cur.execute(
                """INSERT INTO retail_sales (transaction_id, customer_id, product_name, amount, sale_date) 
                   VALUES (%s, %s, %s, %s, %s) ON CONFLICT (transaction_id) DO NOTHING""",
                (int(row['transaction_id']), row['customer_id'], row['product_name'], float(row['amount']), row['date'])
            )

        conn.commit()
        print(f"Successfully loaded {len(df)} rows into the Database!")

        cur.close()
        conn.close()
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    run_retail_pipeline()