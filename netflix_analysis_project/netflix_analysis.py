import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create visual directory
os.makedirs('visuals', exist_ok=True)

def run_netflix_analysis():
    print("Starting Netflix Data Analysis...")
    
    # 1. Load Data
    df = pd.read_csv('data/netflix_titles.csv')
    df['date_added'] = pd.to_datetime(df['date_added'].str.strip())
    df['year_added'] = df['date_added'].dt.year
    
    # 2. Content Type Distribution (Movies vs TV Shows)
    type_counts = df['type'].value_counts()
    plt.figure(figsize=(8, 6))
    plt.pie(type_counts, labels=type_counts.index, autopct='%1.1f%%', colors=['#E50914', '#221F1F'])
    plt.title('Netflix Content Distribution (Movies vs TV Shows)')
    plt.savefig('visuals/content_type_dist.png')
    plt.close()
    
    # 3. Content Added Over the Years
    content_by_year = df.groupby(['year_added', 'type']).size().unstack().fillna(0)
    plt.figure(figsize=(12, 6))
    content_by_year.plot(kind='line', marker='o', ax=plt.gca(), color=['#E50914', '#B3B3B3'])
    plt.title('Content Growth on Netflix (2000 - 2024)')
    plt.xlabel('Year Added')
    plt.ylabel('Count of Titles')
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.savefig('visuals/content_growth.png')
    plt.close()
    
    # 4. Top 10 Genres
    # Explode the 'listed_in' column since it contains multiple genres per show
    genres_df = df.copy()
    genres_df['listed_in'] = genres_df['listed_in'].str.split(', ')
    genres_exploded = genres_df.explode('listed_in')
    top_genres = genres_exploded['listed_in'].value_counts().head(10)
    
    plt.figure(figsize=(10, 6))
    sns.barplot(x=top_genres.values, y=top_genres.index, palette='Reds_r')
    plt.title('Top 10 Genres on Netflix')
    plt.xlabel('Count of Titles')
    plt.savefig('visuals/top_genres.png')
    plt.close()
    
    # 5. Country-wise Content Production
    top_countries = df['country'].value_counts().head(10)
    plt.figure(figsize=(10, 6))
    sns.barplot(x=top_countries.values, y=top_countries.index, palette='viridis')
    plt.title('Top 10 Countries for Netflix Content')
    plt.savefig('visuals/top_countries.png')
    plt.close()
    
    print("Analysis complete. Visuals saved to 'visuals/'.")

if __name__ == "__main__":
    run_netflix_analysis()
