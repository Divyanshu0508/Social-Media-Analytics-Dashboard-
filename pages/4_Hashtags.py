import streamlit as st
from database.db_manager import get_metrics_data
from components.auth import logout_ui
from components.charts import plot_top_hashtags, generate_wordcloud

st.set_page_config(page_title="Hashtag Analysis", page_icon="#️⃣", layout="wide")

if 'user_id' not in st.session_state or st.session_state['user_id'] is None:
    st.warning("Please log in from the main page.")
    st.stop()

st.sidebar.title(f"User: {st.session_state.get('username')}")
logout_ui()

st.title("Hashtag Analysis")

df = get_metrics_data(st.session_state['user_id'])

if df.empty:
    st.info("No data available. Please upload your CSV data from the Settings page.")
else:
    st.subheader("Top Performing Hashtags")
    st.plotly_chart(plot_top_hashtags(df), use_container_width=True)
    
    st.markdown("---")
    st.subheader("Hashtag Word Cloud")
    fig = generate_wordcloud(df)
    st.pyplot(fig)
