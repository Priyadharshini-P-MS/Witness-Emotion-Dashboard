import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(page_title="Witness Archive Dashboard", layout="wide")

# Load data
df = pd.read_csv("WitnessArchive_ICEChicago_EmotionUpdated.csv")

st.title("📊 Witness Archive: Emotion & Theme Analysis of ICE Narratives")

# Info box
st.markdown("""
This dashboard presents **emotion and theme analysis** of 520 public narratives and news articles 
documenting ICE raids in Chicago (2015–2025). Filter by category, search excerpts, or explore themes below.
""")

# Filters
st.sidebar.header("🔍 Filters")
selected_theme = st.sidebar.selectbox("Filter by Theme", ["All"] + sorted(df['theme'].unique()))
selected_emotion = st.sidebar.selectbox("Filter by Emotion", ["All"] + sorted(df['emotion'].unique()))
search_query = st.sidebar.text_input("Search in title or summary")

# Apply filters
filtered_df = df.copy()
if selected_theme != "All":
    filtered_df = filtered_df[filtered_df['theme'] == selected_theme]
if selected_emotion != "All":
    filtered_df = filtered_df[filtered_df['emotion'] == selected_emotion]
if search_query:
    filtered_df = filtered_df[
        filtered_df['title'].str.contains(search_query, case=False, na=False) |
        filtered_df['summary'].str.contains(search_query, case=False, na=False)
    ]

# Emotion distribution (Donut)
st.header("🔵 Emotion Distribution")
emotion_counts = filtered_df['emotion'].value_counts().reset_index()
emotion_counts.columns = ['emotion', 'count']
fig1 = px.pie(emotion_counts, names='emotion', values='count', hole=0.4, 
              title="Emotion Distribution in Narratives")
st.plotly_chart(fig1, use_container_width=True)

# Theme distribution (Bar chart)
st.header("🟢 Theme Distribution")
theme_counts = filtered_df['theme'].value_counts().reset_index()
theme_counts.columns = ['theme', 'count']
fig2 = px.bar(theme_counts, x='theme', y='count', title="Theme Frequencies", text='count')
fig2.update_traces(textposition='outside')
st.plotly_chart(fig2, use_container_width=True)

# Article explorer
st.header("📜 Narrative Explorer")
st.dataframe(filtered_df[['title', 'source', 'date', 'emotion', 'theme', 'url']])