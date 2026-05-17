import streamlit as st
import pandas as pd
from fpdf import FPDF
import base64
import os
from database.db_manager import get_metrics_data
from components.auth import logout_ui

st.set_page_config(page_title="Growth Reports", page_icon="📄", layout="wide")

if 'user_id' not in st.session_state or st.session_state['user_id'] is None:
    st.warning("Please log in from the main page.")
    st.stop()

st.sidebar.title(f"User: {st.session_state.get('username')}")
logout_ui()

st.title("Growth Reports")

df = get_metrics_data(st.session_state['user_id'])

if df.empty:
    st.info("No data available to generate reports.")
else:
    st.subheader("Export Data to CSV")
    
    @st.cache_data
    def convert_df(df):
        return df.to_csv(index=False).encode('utf-8')
        
    csv = convert_df(df)
    
    st.download_button(
        label="Download data as CSV",
        data=csv,
        file_name='social_media_data.csv',
        mime='text/csv',
    )
    
    st.markdown("---")
    st.subheader("Generate PDF Report")
    
    if st.button("Generate Summary PDF"):
        # Simple PDF generation using fpdf2
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("helvetica", "B", 16)
        pdf.cell(0, 10, "Social Media Analytics Report", new_x="LMARGIN", new_y="NEXT", align='C')
        
        pdf.set_font("helvetica", "", 12)
        pdf.ln(10)
        
        total_followers = df['followers'].iloc[-1]
        total_likes = df['likes'].sum()
        total_comments = df['comments'].sum()
        
        pdf.cell(0, 10, f"Total Followers: {total_followers}", new_x="LMARGIN", new_y="NEXT")
        pdf.cell(0, 10, f"Total Likes: {total_likes}", new_x="LMARGIN", new_y="NEXT")
        pdf.cell(0, 10, f"Total Comments: {total_comments}", new_x="LMARGIN", new_y="NEXT")
        
        pdf_output = "report.pdf"
        pdf.output(pdf_output)
        
        with open(pdf_output, "rb") as f:
            pdf_bytes = f.read()
            
        st.download_button(
            label="Download PDF Report",
            data=pdf_bytes,
            file_name="social_media_report.pdf",
            mime="application/pdf"
        )
        
        # Cleanup
        if os.path.exists(pdf_output):
            os.remove(pdf_output)
