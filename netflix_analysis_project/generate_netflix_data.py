import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import os

def generate_netflix_data():
    os.makedirs('data', exist_ok=True)
    
    genres = ['Drama', 'Comedy', 'Documentary', 'Action', 'Thriller', 'Horror', 'Sci-Fi', 'Romance', 'Kids', 'Anime']
    countries = ['USA', 'India', 'UK', 'South Korea', 'Canada', 'Japan', 'France', 'Germany', 'Spain', 'Mexico']
    ratings = ['PG-13', 'TV-MA', 'PG', 'TV-14', 'R', 'TV-PG', 'G']
    
    data = []
    for i in range(1, 1001):
        show_type = random.choice(['Movie', 'TV Show'])
        title = f"Title {i}"
        country = random.choice(countries)
        
        # Release year between 2000 and 2024
        release_year = random.randint(2000, 2024)
        
        # Date added usually same or after release year
        days_offset = random.randint(0, 2000)
        date_added = datetime(release_year, 1, 1) + timedelta(days=days_offset)
        
        if show_type == 'Movie':
            duration = f"{random.randint(70, 180)} min"
        else:
            duration = f"{random.randint(1, 10)} Seasons"
            
        data.append({
            'show_id': f's{i}',
            'type': show_type,
            'title': title,
            'country': country,
            'date_added': date_added.strftime('%B %d, %Y'),
            'release_year': release_year,
            'rating': random.choice(ratings),
            'duration': duration,
            'listed_in': f"{random.choice(genres)}, {random.choice(genres)}",
            'description': f"A thrilling {show_type.lower()} about life in {country}."
        })
        
    df = pd.DataFrame(data)
    df.to_csv('data/netflix_titles.csv', index=False)
    print(f"Netflix dataset generated successfully: {len(df)} titles.")

if __name__ == "__main__":
    generate_netflix_data()
