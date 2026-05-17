import plotly.express as px
import plotly.graph_objects as go
from wordcloud import WordCloud
import matplotlib.pyplot as plt
import streamlit as st

def plot_engagement_trend(df, time_col='date'):
    fig = px.line(df, x=time_col, y=['likes', 'comments', 'shares', 'saves'],
                  title='Engagement Trends Over Time',
                  labels={'value': 'Count', 'variable': 'Engagement Type', time_col: 'Date'})
    fig.update_layout(template="plotly_dark" if st.session_state.get('theme', 'dark') == 'dark' else "plotly_white")
    return fig

def plot_follower_growth(df):
    fig = px.area(df, x='date', y='followers', title='Follower Growth')
    fig.update_layout(template="plotly_dark" if st.session_state.get('theme', 'dark') == 'dark' else "plotly_white")
    return fig

def plot_top_hashtags(df):
    hashtag_counts = df['hashtag'].value_counts().reset_index()
    hashtag_counts.columns = ['hashtag', 'count']
    fig = px.bar(hashtag_counts, x='hashtag', y='count', title='Top Used Hashtags',
                 color='count', color_continuous_scale='Viridis')
    fig.update_layout(template="plotly_dark" if st.session_state.get('theme', 'dark') == 'dark' else "plotly_white")
    return fig

def generate_wordcloud(df):
    text = " ".join(hashtag for hashtag in df.hashtag.dropna())
    wordcloud = WordCloud(width=800, height=400, background_color='black').generate(text)
    
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.imshow(wordcloud, interpolation='bilinear')
    ax.axis("off")
    return fig

def plot_engagement_breakdown(df):
    totals = df[['likes', 'comments', 'shares', 'saves']].sum()
    fig = px.pie(names=totals.index, values=totals.values, title='Engagement Breakdown')
    fig.update_layout(template="plotly_dark" if st.session_state.get('theme', 'dark') == 'dark' else "plotly_white")
    return fig
