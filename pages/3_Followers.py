import streamlit as st
from database.db_manager import get_metrics_data
from components.auth import logout_ui
from components.charts import plot_follower_growth

st.set_page_config(page_title="Followers Tracker", page_icon="👥", layout="wide")

if 'user_id' not in st.session_state or st.session_state['user_id'] is None:
    st.warning("Please log in from the main page.")
    st.stop()

st.sidebar.title(f"User: {st.session_state.get('username')}")
logout_ui()

st.title("Follower Tracking")

df = get_metrics_data(st.session_state['user_id'])

if df.empty:
    st.info("No data available. Please upload your CSV data from the Settings page.")
else:
    col1, col2 = st.columns(2)
    
    current_followers = df['followers'].iloc[-1]
    previous_followers = df['followers'].iloc[-2] if len(df) > 1 else current_followers
    growth = current_followers - previous_followers
    
    col1.metric("Current Followers", f"{current_followers:,}", delta=int(growth))
    
    st.plotly_chart(plot_follower_growth(df), use_container_width=True)
