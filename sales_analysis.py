import pandas as pd
import numpy as np

# Sample sales data
data = {
    'Product': ['Apples', 'Bananas', 'Oranges', 'Grapes', 'Mangoes'],
    'Monday': [20, 30, 25, 10, 15],
    'Tuesday': [22, 34, 30, 12, 18],
    'Wednesday': [18, 28, 27, 14, 16],
    'Thursday': [25, 32, 22, 10, 20],
    'Friday': [30, 35, 29, 15, 25]
}

# Create DataFrame
df = pd.DataFrame(data)

# Set product as index (optional)
df.set_index('Product', inplace=True)

# Total units sold per product (row-wise sum)
df['Total Units Sold'] = np.sum(df, axis=1)

# Average daily sales per product
df['Average Daily Sales'] = np.mean(df.iloc[:, :5], axis=1)

# Total units sold each day (column-wise sum)
daily_sales = df.iloc[:, :5].sum()

# Best selling product
best_selling = df['Total Units Sold'].idxmax()

# Display the results
print("Sales Data:\n", df)
print("\nTotal Units Sold Each Day:\n", daily_sales)
print("\nBest Selling Product:", best_selling)
