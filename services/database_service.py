
import sqlite3
import pandas as pd

from config import DATABASE_PATH
from services.data_service import load_data, clean_data


def get_connection():
    return sqlite3.connect(DATABASE_PATH)


def create_database():

    # Create database folder if it does not exist
    DATABASE_PATH.parent.mkdir(
        parents=True, exist_ok=True
    )

    # Load and clean the dataset
    raw_df = load_data()
    df = clean_data(raw_df)

    # Store cleaned data in SQLite
    conn = get_connection()

    try:
        df.to_sql(
            "sales",
            conn,
            if_exists="replace",
            index=False
        )

        print("Database created successfully!")
        print(f"Database location: {DATABASE_PATH}")
        print(f"Total records inserted: {len(df)}")

    finally:
        conn.close()


def execute_query(query):

    # Open database in read-only mode
    conn = sqlite3.connect(
        DATABASE_PATH.resolve().as_uri() + "?mode=ro",
        uri=True
    )

    try:
        result = pd.read_sql_query(query, conn)
        return result

    finally:
        conn.close()


def get_schema():

    schema = execute_query(
        "PRAGMA table_info(sales)"
    )

    return schema[["name", "type"]]


if __name__ == "__main__":

    create_database()

    print("\nDatabase Schema:")
    print(get_schema())

    print("\nSample Records:")
    print(execute_query(
        "SELECT * FROM sales LIMIT 5"
    ))

    print("\nBusiness Summary:")

    query = """
        SELECT
            COUNT(*) AS total_records,
            ROUND(SUM(sales), 2) AS total_sales,
            ROUND(SUM(profit), 2) AS total_profit,
            SUM(quantity) AS total_quantity,
            COUNT(DISTINCT customer_id) AS total_customers
        FROM sales
    """

    print(execute_query(query))

    print("\nDatabase testing completed successfully!")
