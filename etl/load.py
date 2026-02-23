import snowflake.connector
import pandas as pd
from dotenv import load_dotenv
import os

load_dotenv("config/config.env")

def load_to_snowflake(df):

    conn = snowflake.connector.connect(
        user=os.getenv("SNOWFLAKE_USER"),
        password=os.getenv("SNOWFLAKE_PASSWORD"),
        account=os.getenv("SNOWFLAKE_ACCOUNT"),
        warehouse=os.getenv("SNOWFLAKE_WAREHOUSE"),
        database=os.getenv("SNOWFLAKE_DATABASE"),
        schema=os.getenv("SNOWFLAKE_SCHEMA")
    )

    cursor = conn.cursor()

    insert_query = """
    INSERT INTO FACT_PROPERTY (
        brokered_by, status, price, bed, bath, acre_lot,
        street, city, state, zip_code, house_size, prev_sold_date
    )
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """

    for _, row in df.iterrows():

        values = (
            row['brokered_by'],
            row['status'],
            float(row['price']) if pd.notna(row['price']) else None,
            int(row['bed']) if pd.notna(row['bed']) else None,
            float(row['bath']) if pd.notna(row['bath']) else None,
            float(row['acre_lot']) if pd.notna(row['acre_lot']) else None,
            row['street'],
            row['city'],
            row['state'],
            row['zip_code'],
            float(row['house_size']) if pd.notna(row['house_size']) else None,
            row['prev_sold_date'].strftime('%Y-%m-%d')
            if pd.notna(row['prev_sold_date'])
            else None
        )

        cursor.execute(insert_query, values)

    conn.commit()
    cursor.close()
    conn.close()

    print("✅ Data loaded successfully into Snowflake")