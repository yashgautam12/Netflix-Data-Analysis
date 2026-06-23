import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration
st.set_page_config(page_title="Netflix Data Analysis", layout="wide")

# Title
st.title("🎬 Netflix Data Analysis Dashboard")

# Load data
df = pd.read_csv("netflix_titles.csv")

# Display dataset
st.header("Dataset Preview")
st.dataframe(df.head())

# Movies vs TV Shows
st.header("Movies vs TV Shows")

type_count = df['type'].value_counts()

fig1 = px.pie(
    values=type_count.values,
    names=type_count.index,
    title="Movies vs TV Shows"
)

st.plotly_chart(fig1)

# Top 10 Countries
st.header("Top 10 Countries")

top_countries = df['country'].value_counts().head(10)

fig2 = px.bar(
    x=top_countries.index,
    y=top_countries.values,
    labels={'x': 'Country', 'y': 'Count'},
    title="Top 10 Countries with Most Content"
)

st.plotly_chart(fig2)

# Content Added by Year
df['date_added'] = df['date_added'].str.strip()
df['date_added'] = pd.to_datetime(df['date_added'], format='mixed', errors='coerce')
df['year_added'] = df['date_added'].dt.year

year_count = df['year_added'].value_counts().sort_index()

fig3 = px.line(
    x=year_count.index,
    y=year_count.values,
    labels={'x': 'Year', 'y': 'Titles Added'},
    title="Content Added Over Time"
)

st.plotly_chart(fig3)