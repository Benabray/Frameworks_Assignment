# Part 4: Streamlit App

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

# Load cleaned data
df = pd.read_csv('cleaned_metadata.csv')

# App title and description
st.title("📊 CORD-19 Data Explorer")
st.write("Explore COVID-19 research papers by year, journal, and title keywords.")

# Sidebar filters
st.sidebar.header("🔍 Filter Options")
year_range = st.sidebar.slider("Select publication year range", int(df['year'].min()), int(df['year'].max()), (2020, 2021))
selected_journals = st.sidebar.multiselect("Select journals", options=df['journal'].unique(), default=df['journal'].unique())

# Filter data
filtered_df = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]
filtered_df = filtered_df[filtered_df['journal'].isin(selected_journals)]

# Show sample data
st.subheader("📄 Sample of Filtered Data")
st.dataframe(filtered_df[['title', 'publish_time', 'journal', 'source_x']])

# Publications by year
st.subheader("📅 Publications by Year")
year_counts = filtered_df['year'].value_counts().sort_index()
fig1, ax1 = plt.subplots()
sns.barplot(x=year_counts.index, y=year_counts.values, ax=ax1, palette='Blues')
ax1.set_title("Publications by Year")
st.pyplot(fig1)

# Top journals
st.subheader("📚 Top Journals")
top_journals = filtered_df['journal'].value_counts().head(5)
fig2, ax2 = plt.subplots()
sns.barplot(x=top_journals.values, y=top_journals.index, ax=ax2, palette='Greens')
ax2.set_title("Top Journals Publishing COVID-19 Research")
st.pyplot(fig2)

# Word cloud of titles
st.subheader("☁ Word Cloud of Paper Titles")
all_titles = ' '.join(filtered_df['title'].dropna().astype(str))
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(all_titles)
fig3, ax3 = plt.subplots()
ax3.imshow(wordcloud, interpolation='bilinear')
ax3.axis('off')
st.pyplot(fig3)

# Source distribution
st.subheader("🏷 Distribution by Source")
source_counts = filtered_df['source_x'].value_counts()
fig4, ax4 = plt.subplots()
sns.barplot(x=source_counts.values, y=source_counts.index, ax=ax4, palette='Purples')
ax4.set_title("Distribution of Papers by Source")
st.pyplot(fig4)