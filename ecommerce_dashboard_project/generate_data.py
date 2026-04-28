import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import os

# Create directory if not exists
os.makedirs('data', exist_ok=True)

# Configuration
NUM_ORDERS = 5000
STATES = ['Maharashtra', 'Madhya Pradesh', 'Uttar Pradesh', 'Delhi', 'Rajasthan', 'Gujarat', 'Karnataka', 'Tamil Nadu']
CATEGORIES = {
    'Clothing': ['T-shirt', 'Jeans', 'Shirt', 'Saree', 'Kurti'],
    'Electronics': ['Phone', 'Laptop', 'Printers', 'Accessories'],
    'Furniture': ['Chairs', 'Tables', 'Bookcases', 'Sofas']
}
PAYMENT_MODES = ['COD', 'UPI', 'Debit Card', 'Credit Card', 'EMI']
CUSTOMERS = ['Harivansh', 'Shiva', 'Madhav', 'Priyanka', 'Rahul', 'Anjali', 'Amit', 'Sneha']

# Generate Orders Data
orders = []
start_date = datetime(2023, 1, 1)

for i in range(NUM_ORDERS):
    order_date = start_date + timedelta(days=random.randint(0, 365))
    category = random.choice(list(CATEGORIES.keys()))
    sub_category = random.choice(CATEGORIES[category])
    
    # Pricing logic
    if category == 'Electronics':
        amount = random.randint(5000, 50000)
        profit_pct = random.uniform(0.05, 0.15)
    elif category == 'Furniture':
        amount = random.randint(2000, 20000)
        profit_pct = random.uniform(0.1, 0.25)
    else:
        amount = random.randint(500, 5000)
        profit_pct = random.uniform(0.15, 0.4)
    
    # Introduce some losses
    if random.random() < 0.1: # 10% chance of loss
        profit_pct = -random.uniform(0.05, 0.2)
        
    profit = round(amount * profit_pct, 2)
    quantity = random.randint(1, 5)
    
    orders.append({
        'Order_ID': f'OD{1000 + i}',
        'Order_Date': order_date.strftime('%Y-%m-%d'),
        'Customer_Name': random.choice(CUSTOMERS),
        'State': random.choice(STATES),
        'Category': category,
        'Sub_Category': sub_category,
        'Payment_Mode': random.choice(PAYMENT_MODES),
        'Amount': amount,
        'Profit': profit,
        'Quantity': quantity
    })

df_orders = pd.DataFrame(orders)

# Save to CSV (Excel compatible)
df_orders.to_csv('data/madhav_orders.csv', index=False)

print(f"Successfully generated {NUM_ORDERS} orders and saved to data/madhav_orders.csv")

# Print Summary for Verification
print("\n--- Dataset Summary ---")
print(f"Total Amount: ₹{df_orders['Amount'].sum():,.2f}")
print(f"Total Profit: ₹{df_orders['Profit'].sum():,.2f}")
print(f"Top 3 States:\n{df_orders.groupby('State')['Amount'].sum().nlargest(3)}")
