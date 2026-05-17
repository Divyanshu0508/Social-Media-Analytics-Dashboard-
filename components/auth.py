import streamlit as st
from database.db_manager import create_user, verify_user

def init_session_state():
    if 'user_id' not in st.session_state:
        st.session_state['user_id'] = None
    if 'username' not in st.session_state:
        st.session_state['username'] = None

def login_register_ui():
    init_session_state()

    if st.session_state['user_id'] is not None:
        return True # User is logged in

    st.markdown("<h1 style='text-align: center;'>Social Media Analytics Dashboard</h1>", unsafe_allow_html=True)
    st.markdown("<h3 style='text-align: center;'>Please Login or Register</h3>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        tab1, tab2 = st.tabs(["Login", "Register"])
        
        with tab1:
            st.subheader("Login")
            login_username = st.text_input("Username", key="login_user")
            login_password = st.text_input("Password", type="password", key="login_pass")
            if st.button("Login"):
                if login_username and login_password:
                    user_id = verify_user(login_username, login_password)
                    if user_id:
                        st.session_state['user_id'] = user_id
                        st.session_state['username'] = login_username
                        st.success(f"Welcome back, {login_username}!")
                        st.rerun()
                    else:
                        st.error("Invalid username or password.")
                else:
                    st.warning("Please enter both username and password.")

        with tab2:
            st.subheader("Register")
            reg_username = st.text_input("Username", key="reg_user")
            reg_password = st.text_input("Password", type="password", key="reg_pass")
            reg_confirm = st.text_input("Confirm Password", type="password", key="reg_conf")
            
            if st.button("Register"):
                if reg_username and reg_password and reg_confirm:
                    if reg_password != reg_confirm:
                        st.error("Passwords do not match.")
                    else:
                        success = create_user(reg_username, reg_password)
                        if success:
                            st.success("Registration successful! Please login.")
                        else:
                            st.error("Username already exists.")
                else:
                    st.warning("Please fill out all fields.")
    
    return False

def logout_ui():
    if st.sidebar.button("Logout"):
        st.session_state['user_id'] = None
        st.session_state['username'] = None
        st.rerun()
