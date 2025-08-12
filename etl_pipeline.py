import pandas as pd

def load_data():
    try:
        df = pd.read_csv("sales_transactions.csv")
        return df
    except FileNotFoundError:
        print("File 'sales_transactions.csv' not found.")
        return None

def clean_data(df):
    if df is None:
        return None
    # Remove same rows
    df.drop_duplicates(inplace = True)

    # Change date text to date type
    df['date'] = pd.to_datetime(df.get('transaction_date', pd.NaT), errors='coerce')

    # Fill NaN dates forward and backward
    df['date'] = df['date'].ffill().bfill()

    # Make product names lowercase with no extra spaces
    df['product_name'] = df['product_name'].str.strip().str.lower()

    # Keep only rows with quantity > 0
    df = df[pd.to_numeric(df['quantity'], errors='coerce') > 0].copy()

    # Convert to numeric
    df['unit_price'] = pd.to_numeric(df['unit_price'], errors='coerce')
    df['quantity'] = pd.to_numeric(df['quantity'], errors='coerce')
    
    # Fill missing prices with the median
    df['unit_price'] = df.groupby('product_name')['unit_price'].transform(lambda x: x.fillna(x.median()))

    # Calculate revenue
    df['total_revenue'] = df['unit_price'] * df['quantity']

    return df

def aggregate_data(df):
    if df is None:
        return pd.DataFrame()
    
    if 'product_name' in df.columns:
        # Sum revenue for each product
        return df.groupby('product_name')['total_revenue'].sum()


def main():
    df = load_data()
    df_clean = clean_data(df)
    summary = aggregate_data(df_clean)
    print("Revenue summary per product:")
    print(summary)

if __name__ == "__main__":
    main()