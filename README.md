# Sales Data Analyzer

A small Python project that uses **Pandas** to clean and analyze
sales data.

The sample data has some problems on purpose: a few empty values
and one duplicate row, like real data often has.

## What it does

- Reads sales data from `sales.csv` into a Pandas DataFrame
- Checks missing (empty) values in every column
- Cleans the data: removes empty rows and duplicate rows
- Creates a new `amount` column (quantity x price)
- Calculates total sales and average order value
- Shows sales by product, by city and by category
- Finds the best selling product by quantity
- Saves the cleaned data to `cleaned_sales.csv`

## What I learned

- A DataFrame is like an Excel table in Python
- Reading a CSV file with `pd.read_csv`
- Finding missing values with `isnull().sum()`
- Cleaning data with `dropna()` and `drop_duplicates()`
- Making a new column from two old columns
- `groupby()` to make groups and calculate totals
- `sort_values()` to arrange results
- `idxmax()` to find the name of the biggest value
- Saving data back to CSV with `to_csv()`

## How to run

1. Open this folder in VS Code.
2. Open the terminal in VS Code.
3. Install Pandas:

```
pip install pandas
```

4. Run the program:

```
python main.py
```

If `python` does not work on your computer, use `py` instead:

```
py -m pip install pandas
py main.py
```

## Sample output

```
Sales Data Analyzer
-------------------
Total rows in file : 25
Columns            : ['order_id', 'product', 'category', 'city', 'quantity', 'price']

Missing values:
order_id    0
product     0
category    0
city        0
quantity    1
price       1

Rows after cleaning: 22

Total sales   : Rs 2592500
Average order : Rs 117840.9

Sales by product:
- Laptop : Rs 1200000
- Mobile Phone : Rs 765000
...

Sales by city:
- Lahore : Rs 1178000
- Islamabad : Rs 890500
- Karachi : Rs 524000

Best selling product: T-Shirt - 60 pieces
Cleaned data saved in cleaned_sales.csv
```

## Project structure

```
sales-data-analyzer/
|-- main.py           # main program
|-- sales.csv         # sample sales data (with some empty/duplicate rows)
|-- requirements.txt  # libraries needed
|-- README.md
```

`cleaned_sales.csv` is created when the program runs.
