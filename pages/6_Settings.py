import streamlit as st
import pandas as pd
from database.db_manager import save_metrics_data
from components.auth import logout_ui

st.set_page_config(page_title="Settings", page_icon="⚙️", layout="wide")

if 'user_id' not in st.session_state or st.session_state['user_id'] is None:
    st.warning("Please log in from the main page.")
    st.stop()

st.sidebar.title(f"User: {st.session_state.get('username')}")
logout_ui()

st.title("Settings")

st.subheader("Data Upload")
st.markdown("Upload your social media metrics CSV file. The file should contain the following columns: `date, followers, likes, comments, shares, saves, impressions, reach, hashtag`")

uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file)
        
        required_columns = ['date', 'followers', 'likes', 'comments', 'shares', 'saves', 'impressions', 'reach', 'hashtag']
        if all(col in df.columns for col in required_columns):
            if st.button("Upload to Database"):
                save_metrics_data(st.session_state['user_id'], df)
                st.success("Data successfully uploaded to the database!")
                st.balloons()
        else:
            st.error(f"Missing required columns. Please ensure the CSV has: {', '.join(required_columns)}")
    except Exception as e:
        st.error(f"Error reading file: {e}")

st.markdown("---")
st.subheader("Appearance")
theme = st.selectbox("Select Theme", ["Dark", "Light"], index=0 if st.session_state.get('theme', 'Dark') == 'Dark' else 1)
if theme:
    st.session_state['theme'] = theme.lower()
    st.info(f"Theme set to {theme}. Plots will update on the next render.")
