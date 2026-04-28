import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

def generate_covid_data():
    os.makedirs('data', exist_ok=True)
    
    countries = ['USA', 'India', 'Brazil', 'UK', 'France', 'Germany', 'Italy', 'Spain', 'Canada', 'Australia']
    start_date = datetime(2023, 1, 1)
    days = 180  # 6 months of data
    
    data = []
    
    for country in countries:
        # Base numbers for each country
        base_cases = np.random.randint(1000, 5000)
        
        for d in range(days):
            date = start_date + timedelta(days=d)
            
            # Simulate daily fluctuations and waves
            wave = np.sin(d / 10) * 500 + 1000
            new_cases = int(max(0, np.random.normal(wave, wave * 0.2)))
            
            # Deaths usually 1-3% of cases with a slight lag (simulated here same day for simplicity)
            new_deaths = int(new_cases * np.random.uniform(0.01, 0.03))
            
            # Recoveries usually 80-95% of cases
            new_recovered = int(new_cases * np.random.uniform(0.8, 0.95))
            
            data.append({
                'Date': date,
                'Country': country,
                'New_Cases': new_cases,
                'New_Deaths': new_deaths,
                'New_Recovered': new_recovered
            })
            
    df = pd.DataFrame(data)
    
    # Calculate Cumulative Totals
    df = df.sort_values(['Country', 'Date'])
    df['Total_Cases'] = df.groupby('Country')['New_Cases'].cumsum()
    df['Total_Deaths'] = df.groupby('Country')['New_Deaths'].cumsum()
    df['Total_Recovered'] = df.groupby('Country')['New_Recovered'].cumsum()
    
    # Save to CSV
    df.to_csv('data/covid_global_data.csv', index=False)
    print(f"COVID-19 Data generated successfully: {len(df)} rows.")

if __name__ == "__main__":
    generate_covid_data()
