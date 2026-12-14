# Sales Data Analyzer
# This program uses Pandas to clean sales data from a CSV file
# and find total sales, best products, best cities and more.
# A Pandas DataFrame is like an Excel table in Python:
# rows are orders and columns are product, city, price, etc.

import pandas as pd


def main():
    # Read the CSV file into a DataFrame (table)
    df = pd.read_csv("sales.csv")

    print("Sales Data Analyzer")
    print("-------------------")
    print("Total rows in file :", len(df))
    print("Columns            :", list(df.columns))

    # Check missing values in every column.
    # isnull() marks empty cells, sum() counts them.
    print("")
    print("Missing values:")
    print(df.isnull().sum())

    # Clean the data:
    # dropna() removes rows with any empty value
    # drop_duplicates() removes repeated rows
    df = df.dropna()
    df = df.drop_duplicates()

    # quantity became decimal (like 2.0) because of empty cells.
    # Convert it back to whole numbers.
    df["quantity"] = df["quantity"].astype(int)
    df["price"] = df["price"].astype(int)

    print("")
    print("Rows after cleaning:", len(df))

    # Make a new column: amount = quantity x price
    df["amount"] = df["quantity"] * df["price"]

    total_sales = df["amount"].sum()
    average_order = df["amount"].mean()

    print("")
    print("Total sales   : Rs", total_sales)
    print("Average order : Rs", round(average_order, 1))

    # groupby() makes groups, like one group for every product.
    # Then sum() adds the amount of every group.
    # sort_values() arranges from biggest to smallest.
    product_sales = df.groupby("product")["amount"].sum()
    product_sales = product_sales.sort_values(ascending=False)

    print("")
    print("Sales by product:")
    for product, amount in product_sales.items():
        print("-", product, ": Rs", amount)

    city_sales = df.groupby("city")["amount"].sum()
    city_sales = city_sales.sort_values(ascending=False)

    print("")
    print("Sales by city:")
    for city, amount in city_sales.items():
        print("-", city, ": Rs", amount)

    category_sales = df.groupby("category")["amount"].sum()
    category_sales = category_sales.sort_values(ascending=False)

    print("")
    print("Sales by category:")
    for category, amount in category_sales.items():
        print("-", category, ": Rs", amount)

    # Best selling product by quantity (how many pieces sold).
    # idxmax() gives the name (index) of the biggest value,
    # like argmax in NumPy, but here it gives the product name.
    product_quantity = df.groupby("product")["quantity"].sum()
    best_product = product_quantity.idxmax()

    print("")
    print("Best selling product:", best_product,
          "-", product_quantity.max(), "pieces")

    # Save the cleaned data into a new CSV file.
    # index=False means: do not write row numbers in the file.
    df.to_csv("cleaned_sales.csv", index=False)
    print("Cleaned data saved in cleaned_sales.csv")


main()
