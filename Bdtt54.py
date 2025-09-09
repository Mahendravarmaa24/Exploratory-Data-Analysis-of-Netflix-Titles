import pandas as pd

# Upload dataset
df = pd.read_csv('netflix_titles.csv')

# Display first few rows of the dataset
print(df)

import matplotlib.pyplot as plt

# Count the number of movies and TV shows by type
type_counts = df['type'].value_counts()

# Create bar chart
plt.figure(figsize=(8, 6))
type_counts.plot(kind='bar', color='skyblue')
plt.title('Number of Movies and TV Shows on Netflix')
plt.xlabel('Type')
plt.ylabel('Count')
plt.xticks(rotation=0)
plt.show()

# Create pie chart
plt.figure(figsize=(8, 8))
type_counts.plot(kind='pie', autopct='%1.1f%%', colors=['lightcoral', 'lightskyblue'])
plt.title('Distribution of Movies and TV Shows on Netflix')
plt.ylabel('')
plt.show()

# Create histogram
plt.figure(figsize=(10, 6))
plt.hist(df['release_year'], bins=range(2000, 2023), color='skyblue', edgecolor='black')
plt.title('Distribution of Release Years')
plt.xlabel('Release Year')
plt.ylabel('Frequency')
plt.xticks(range(2000, 2023), rotation=90)
plt.show()

# Group data by release year and count the number of titles per year
year_counts = df.groupby('release_year').size()

# Create line chart
plt.figure(figsize=(10, 6))
year_counts.plot(kind='line', marker='o', color='green')
plt.title('Release Year Trends')
plt.xlabel('Release Year')
plt.ylabel('Number of Titles')
plt.grid(True)
plt.show()

import seaborn as sns

# Create heatmap for release year vs. rating
heatmap_data = df.pivot_table(index='release_year', columns='rating', values='show_id', aggfunc='count')
plt.figure(figsize=(12, 8))
sns.heatmap(heatmap_data, cmap='YlGnBu')
plt.title('Heatmap of Release Year vs. Rating')
plt.xlabel('Rating')
plt.ylabel('Release Year')
plt.show()

# Create scatter plot for release year vs. duration
plt.figure(figsize=(10, 6))
plt.scatter(df['release_year'], df['duration'].str.extract('(\d+)').astype(float), alpha=0.5)
plt.title('Release Year vs. Duration')
plt.xlabel('Release Year')
plt.ylabel('Duration (minutes)')
plt.show()

