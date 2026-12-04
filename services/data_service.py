import pandas as pd
from config import DATA_PATH


def load_data():
    df = pd.read_csv(DATA_PATH, encoding="latin1")
    return df


def clean_data(df):
    df = df.copy()

    # Standardize column names
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace("-", "_")
    )

    # Remove duplicate records
    df = df.drop_duplicates()

    # Convert date columns
    df["order_date"] = pd.to_datetime(
        df["order_date"], format="%m/%d/%Y"
    )

    df["ship_date"] = pd.to_datetime(
        df["ship_date"], format="%m/%d/%Y"
    )

    # Convert numeric columns
    numeric_columns = [
        "sales", "profit", "quantity", "discount"
    ]

    for col in numeric_columns:
        df[col] = pd.to_numeric(
            df[col], errors="coerce"
        )

    # Remove invalid essential values
    df = df.dropna(
        subset=["sales", "profit", "order_date"]
    )

    # Create additional analytical columns
    df["year"] = df["order_date"].dt.year
    df["month"] = df["order_date"].dt.month
    df["month_name"] = df["order_date"].dt.month_name()

    df["shipping_days"] = (
        df["ship_date"] - df["order_date"]
    ).dt.days

    df["profit_margin"] = (
        df["profit"] / df["sales"].replace(0, float("nan"))
    ) * 100

    return df


if __name__ == "__main__":

    raw_df = load_data()

    print("Original dataset:", raw_df.shape)

    cleaned_df = clean_data(raw_df)

    print("Cleaned dataset:", cleaned_df.shape)

    print("\nColumn Names:")
    print(cleaned_df.columns.tolist())

    print("\nMissing Values:")
    print(cleaned_df.isnull().sum())

    print("\nCleaned Data:")
    print(cleaned_df.head())

    print("\nData cleaning completed successfully!")