import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import os

# Create visual directory
os.makedirs('visuals', exist_ok=True)

def run_analysis():
    print("Starting Data Analysis...")
    
    # 1. Load Data
    orders = pd.read_csv('data/orders.csv', parse_dates=['order_date'])
    customers = pd.read_csv('data/customers.csv')
    products = pd.read_csv('data/products.csv')
    
    # 2. Basic Stats
    print(f"Total Revenue: ${orders['total_amount'].sum():,.2f}")
    
    # 3. Monthly Revenue Trend
    monthly_sales = orders.resample('M', on='order_date')['total_amount'].sum().reset_index()
    
    plt.figure(figsize=(10, 6))
    sns.lineplot(data=monthly_sales, x='order_date', y='total_amount', marker='o')
    plt.title('Monthly Revenue Trend (2024)')
    plt.xlabel('Month')
    plt.ylabel('Revenue ($)')
    plt.grid(True)
    plt.savefig('visuals/monthly_revenue.png')
    plt.close()
    
    # 4. Product Category Performance
    merged_data = orders.merge(products, on='product_id')
    cat_sales = merged_data.groupby('category')['total_amount'].sum().sort_values(ascending=False).reset_index()
    
    plt.figure(figsize=(10, 6))
    sns.barplot(data=cat_sales, x='total_amount', y='category', palette='viridis')
    plt.title('Revenue by Product Category')
    plt.xlabel('Revenue ($)')
    plt.savefig('visuals/category_performance.png')
    plt.close()
    
    # 5. RFM Analysis (Recency, Frequency, Monetary)
    # Reference date for recency (max date + 1 day)
    ref_date = orders['order_date'].max() + pd.Timedelta(days=1)
    
    rfm = orders.groupby('customer_id').agg({
        'order_date': lambda x: (ref_date - x.max()).days,
        'order_id': 'count',
        'total_amount': 'sum'
    }).rename(columns={
        'order_date': 'Recency',
        'order_id': 'Frequency',
        'total_amount': 'Monetary'
    })
    
    # Scoring (1-5, 5 being best)
    rfm['R_Score'] = pd.qcut(rfm['Recency'], 5, labels=[5, 4, 3, 2, 1])
    rfm['F_Score'] = pd.qcut(rfm['Frequency'].rank(method='first'), 5, labels=[1, 2, 3, 4, 5])
    rfm['M_Score'] = pd.qcut(rfm['Monetary'], 5, labels=[1, 2, 3, 4, 5])
    
    rfm['RFM_Score'] = rfm['R_Score'].astype(int) + rfm['F_Score'].astype(int) + rfm['M_Score'].astype(int)
    
    # Define Segments
    def segment_customer(score):
        if score >= 12: return 'Champions'
        elif score >= 9: return 'Loyal Customers'
        elif score >= 6: return 'At Risk'
        else: return 'Lost'
        
    rfm['Segment'] = rfm['RFM_Score'].apply(segment_customer)
    
    # Visualize Segments
    segment_counts = rfm['Segment'].value_counts()
    plt.figure(figsize=(8, 8))
    plt.pie(segment_counts, labels=segment_counts.index, autopct='%1.1f%%', colors=sns.color_palette('pastel'))
    plt.title('Customer Segments (RFM Analysis)')
    plt.savefig('visuals/customer_segments.png')
    plt.close()
    
    rfm.to_csv('data/customer_rfm.csv')
    print("Analysis complete. Visuals saved to 'visuals/' and RFM data to 'data/'.")

if __name__ == "__main__":
    run_analysis()
