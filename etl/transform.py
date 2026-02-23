import pandas as pd

def transform_data(df):

    df = df.drop_duplicates()

    df['price'] = pd.to_numeric(df['price'], errors='coerce')
    df['bed'] = pd.to_numeric(df['bed'], errors='coerce')
    df['bath'] = pd.to_numeric(df['bath'], errors='coerce')
    df['house_size'] = pd.to_numeric(df['house_size'], errors='coerce')

    df['prev_sold_date'] = pd.to_datetime(df['prev_sold_date'], errors='coerce')

    df = df.dropna(subset=['price'])

    print("Data transformed successfully")

    return df