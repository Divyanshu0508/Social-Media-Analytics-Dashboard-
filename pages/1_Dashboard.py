import streamlit as st
from database.db_manager import get_metrics_data
from components.auth import logout_ui

st.set_page_config(page_title="Dashboard", page_icon="📊", layout="wide")

if 'user_id' not in st.session_state or st.session_state['user_id'] is None:
    st.warning("Please log in from the main page.")
    st.stop()

st.sidebar.title(f"User: {st.session_state.get('username')}")
logout_ui()

st.title("Main Dashboard")

df = get_metrics_data(st.session_state['user_id'])

if df.empty:
    st.info("No data available. Please upload your CSV data from the Settings page.")
else:
    # Summary Cards
    col1, col2, col3, col4 = st.columns(4)
    
    total_followers = df['followers'].iloc[-1] if not df.empty else 0
    total_likes = df['likes'].sum()
    total_comments = df['comments'].sum()
    
    # Calculate Engagement Rate: (Likes + Comments + Shares + Saves) / Impressions
    total_engagements = df[['likes', 'comments', 'shares', 'saves']].sum().sum()
    total_impressions = df['impressions'].sum()
    engagement_rate = (total_engagements / total_impressions * 100) if total_impressions > 0 else 0
    
    col1.metric("Total Followers", f"{total_followers:,}")
    col2.metric("Total Likes", f"{total_likes:,}")
    col3.metric("Total Comments", f"{total_comments:,}")
    col4.metric("Engagement Rate", f"{engagement_rate:.2f}%")
    
    st.markdown("---")
    st.subheader("Recent Activity Data")
    st.dataframe(df.sort_values(by='date', ascending=False).head(10), use_container_width=True)
