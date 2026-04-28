import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create visual directory
os.makedirs('visuals', exist_ok=True)

def run_covid_analysis():
    print("Starting COVID-19 Data Analysis...")
    
    # 1. Load Data
    df = pd.read_csv('data/covid_global_data.csv', parse_dates=['Date'])
    
    # 2. Key Metrics Calculation
    # Overall Fatality Rate
    total_cases = df['New_Cases'].sum()
    total_deaths = df['New_Deaths'].sum()
    cfr = (total_deaths / total_cases) * 100
    print(f"Global Case Fatality Rate (CFR): {cfr:.2f}%")
    
    # 3. 7-Day Moving Average for the USA (as an example)
    usa_data = df[df['Country'] == 'USA'].copy()
    usa_data['MA_7_Cases'] = usa_data['New_Cases'].rolling(window=7).mean()
    
    plt.figure(figsize=(12, 6))
    plt.plot(usa_data['Date'], usa_data['New_Cases'], alpha=0.3, label='Daily New Cases')
    plt.plot(usa_data['Date'], usa_data['MA_7_Cases'], color='red', linewidth=2, label='7-Day Moving Average')
    plt.title('COVID-19 Cases in USA (Trend Analysis)')
    plt.xlabel('Date')
    plt.ylabel('Number of Cases')
    plt.legend()
    plt.grid(True)
    plt.savefig('visuals/usa_trends.png')
    plt.close()
    
    # 4. Comparison of Top 5 Countries by Total Deaths
    latest_data = df[df['Date'] == df['Date'].max()]
    top_deaths = latest_data.sort_values('Total_Deaths', ascending=False).head(5)
    
    plt.figure(figsize=(10, 6))
    sns.barplot(data=top_deaths, x='Total_Deaths', y='Country', palette='Reds_r')
    plt.title('Top 5 Countries by Cumulative Deaths')
    plt.savefig('visuals/top_deaths_comparison.png')
    plt.close()
    
    # 5. Recovery Rate Analysis by Country
    latest_data['Recovery_Rate'] = (latest_data['Total_Recovered'] / latest_data['Total_Cases']) * 100
    
    plt.figure(figsize=(10, 6))
    sns.boxplot(data=latest_data, x='Recovery_Rate')
    plt.title('Distribution of Recovery Rates Across Countries')
    plt.savefig('visuals/recovery_rate_dist.png')
    plt.close()
    
    print("Analysis complete. Visuals saved to 'visuals/'.")

if __name__ == "__main__":
    run_covid_analysis()
