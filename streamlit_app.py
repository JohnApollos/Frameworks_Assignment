import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

# ====================================================================
# Streamlit App
# ====================================================================

# Set a title for the app
st.title("CORD-19 Data Explorer 🔬")
st.write("A simple, interactive exploration of COVID-19 research papers.")

# ====================================================================
# Load Data
# ====================================================================
@st.cache_data
def load_data():
    """Loads cleaned data from CSV with caching."""
    try:
        df = pd.read_csv('cleaned_metadata.csv')
        return df
    except FileNotFoundError:
        st.error("Error: 'cleaned_metadata.csv' not found. Please run data_analysis.py first.")
        return pd.DataFrame() # Return an empty DataFrame to avoid errors

df = load_data()

if not df.empty:
    st.sidebar.header("Filter Data")

    # ====================================================================
    # Interactive Widgets
    # ====================================================================
    st.sidebar.subheader("Year Range")
    min_year = int(df['publish_year'].min())
    max_year = int(df['publish_year'].max())
    year_range = st.sidebar.slider(
        "Select publication year range",
        min_value=min_year,
        max_value=max_year,
        value=(2020, max_year)
    )

    # Filter data based on user selection
    filtered_df = df[(df['publish_year'] >= year_range[0]) & (df['publish_year'] <= year_range[1])]

    st.header("1. Publications Over Time")
    # Plot publications over time
    publications_by_year = filtered_df['publish_year'].value_counts().sort_index()
    fig, ax = plt.subplots(figsize=(10, 5))
    publications_by_year.plot(kind='bar', ax=ax, color=sns.color_palette("viridis", len(publications_by_year)))
    ax.set_title('Number of Publications by Year')
    ax.set_xlabel('Year')
    ax.set_ylabel('Number of Papers')
    st.pyplot(fig)
    
    st.header("2. Top 10 Publishing Journals")
    # Plot top 10 journals
    top_journals = filtered_df['journal'].value_counts().head(10)
    fig, ax = plt.subplots(figsize=(12, 6))
    sns.barplot(x=top_journals.values, y=top_journals.index, ax=ax, palette="rocket")
    ax.set_title('Top 10 Publishing Journals')
    ax.set_xlabel('Number of Papers')
    ax.set_ylabel('Journal')
    st.pyplot(fig)

    st.header("3. Word Cloud from Paper Titles")
    # Generate a word cloud from paper titles
    all_titles = ' '.join(filtered_df['title'].str.lower())
    wordcloud = WordCloud(width=800, height=400, background_color='white').generate(all_titles)
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.imshow(wordcloud, interpolation='bilinear')
    ax.axis('off')
    st.pyplot(fig)
    

    st.header("4. Sample Data")
    st.write("A sample of the filtered data:")
    st.dataframe(filtered_df.head(10))