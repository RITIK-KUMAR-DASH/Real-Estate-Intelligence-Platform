from etl.extract import extract_data
from etl.transform import transform_data
from etl.load import load_to_snowflake

def run_pipeline():

    df = extract_data("data/real_estate.csv")

    df = transform_data(df)

    load_to_snowflake(df)

if __name__ == "__main__":
    run_pipeline()