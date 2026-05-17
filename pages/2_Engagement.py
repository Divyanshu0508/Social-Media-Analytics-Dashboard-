import streamlit as st
from database.db_manager import get_metrics_data
from components.auth import logout_ui
from components.charts import plot_engagement_trend, plot_engagement_breakdown

st.set_page_config(page_title="Engagement Analytics", page_icon="📈", layout="wide")

if 'user_id' not in st.session_state or st.session_state['user_id'] is None:
    st.warning("Please log in from the main page.")
    st.stop()

st.sidebar.title(f"User: {st.session_state.get('username')}")
logout_ui()

st.title("Engagement Analytics")

df = get_metrics_data(st.session_state['user_id'])

if df.empty:
    st.info("No data available. Please upload your CSV data from the Settings page.")
else:
    # Resample Options
    resample_option = st.radio("Select Timeframe", ["Daily", "Weekly", "Monthly"], horizontal=True)
    
    df_chart = df.copy()
    if resample_option == "Weekly":
        df_chart = df_chart.resample('W-Mon', on='date').sum().reset_index()
    elif resample_option == "Monthly":
        df_chart = df_chart.resample('M', on='date').sum().reset_index()
    
    st.plotly_chart(plot_engagement_trend(df_chart), use_container_width=True)
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Engagement Breakdown")
        st.plotly_chart(plot_engagement_breakdown(df), use_container_width=True)
    
    with col2:
        st.subheader("Metrics Detail")
        st.dataframe(df[['date', 'likes', 'comments', 'shares', 'saves']].sort_values(by='date', ascending=False), use_container_width=True)
