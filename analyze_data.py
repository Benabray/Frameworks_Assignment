# Part 3: Data Analysis and Visualization

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

# Load cleaned data
df = pd.read_csv('cleaned_metadata.csv')

# 🔹 Count papers by publication year
year_counts = df['year'].value_counts().sort_index()
print("\n📅 Publications by Year:")
print(year_counts)

# 🔹 Top journals
top_journals = df['journal'].value_counts().head(5)
print("\n📚 Top Journals:")
print(top_journals)

# 🔹 Word frequency in titles
all_titles = ' '.join(df['title'].dropna().astype(str))
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(all_titles)

# 🔹 Plot: Publications by Year
plt.figure(figsize=(8, 5))
sns.barplot(x=year_counts.index, y=year_counts.values, palette='Blues')
plt.title('Publications by Year')
plt.xlabel('Year')
plt.ylabel('Number of Papers')
plt.tight_layout()
plt.savefig('visuals/publications_by_year.png')
plt.show()

# 🔹 Plot: Top Journals
plt.figure(figsize=(8, 5))
sns.barplot(x=top_journals.values, y=top_journals.index, palette='Greens')
plt.title('Top Journals Publishing COVID-19 Research')
plt.xlabel('Number of Papers')
plt.ylabel('Journal')
plt.tight_layout()
plt.savefig('visuals/top_journals.png')
plt.show()

# 🔹 Plot: Word Cloud of Titles
plt.figure(figsize=(10, 6))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')
plt.title('Word Cloud of Paper Titles')
plt.tight_layout()
plt.savefig('visuals/title_wordcloud.png')
plt.show()

# 🔹 Plot: Distribution by Source
source_counts = df['source_x'].value_counts()
plt.figure(figsize=(8, 5))
sns.barplot(x=source_counts.values, y=source_counts.index, palette='Purples')
plt.title('Distribution of Papers by Source')
plt.xlabel('Number of Papers')
plt.ylabel('Source')
plt.tight_layout()
plt.savefig('visuals/source_distribution.png')
plt.show()