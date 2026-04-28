import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import os

# Set seed for reproducibility
np.random.seed(42)

def generate_ecommerce_data(n_orders=1000, n_customers=200):
    # Ensure directory exists
    os.makedirs('data', exist_ok=True)
    
    # 1. Customers Data
    customer_ids = [f'CUST-{i:04d}' for i in range(1, n_customers + 1)]
    countries = ['USA', 'UK', 'Germany', 'France', 'Canada', 'India', 'Australia']
    
    customers_df = pd.DataFrame({
        'customer_id': customer_ids,
        'country': [random.choice(countries) for _ in range(n_customers)],
        'signup_date': [datetime(2023, 1, 1) + timedelta(days=random.randint(0, 365)) for _ in range(n_customers)]
    })
    
    # 2. Products Data
    product_categories = ['Electronics', 'Clothing', 'Home & Kitchen', 'Books', 'Beauty']
    n_products = 50
    products_df = pd.DataFrame({
        'product_id': [f'PROD-{i:03d}' for i in range(1, n_products + 1)],
        'category': [random.choice(product_categories) for _ in range(n_products)],
        'price': [round(random.uniform(10, 500), 2) for _ in range(n_products)]
    })
    
    # 3. Orders Data
    order_dates = [datetime(2024, 1, 1) + timedelta(days=random.randint(0, 110)) for _ in range(n_orders)]
    
    orders_list = []
    for i in range(n_orders):
        customer = random.choice(customer_ids)
        order_id = f'ORD-{i:05d}'
        date = order_dates[i]
        
        # Each order has 1-3 items
        items_count = random.randint(1, 3)
        for _ in range(items_count):
            product_row = products_df.sample(1).iloc[0]
            qty = random.randint(1, 2)
            orders_list.append({
                'order_id': order_id,
                'customer_id': customer,
                'product_id': product_row['product_id'],
                'order_date': date,
                'quantity': qty,
                'unit_price': product_row['price'],
                'total_amount': qty * product_row['price']
            })
            
    orders_df = pd.DataFrame(orders_list)
    
    # Save to CSV
    customers_df.to_csv('data/customers.csv', index=False)
    products_df.to_csv('data/products.csv', index=False)
    orders_df.to_csv('data/orders.csv', index=False)
    
    print(f"Data generated successfully in 'data/' folder.")
    print(f"Orders: {len(orders_df)}, Customers: {len(customers_df)}, Products: {len(products_df)}")

if __name__ == "__main__":
    generate_ecommerce_data()
