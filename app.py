import streamlit as st
from Login import login_page
from Signup import signup_page
from Home import home_page

# Set Streamlit page config only once
st.set_page_config(page_title="TypoGenie | Telugu Text Generator", layout="centered")

# Initialize session state for navigation
if 'page' not in st.session_state:
    st.session_state['page'] = 'welcome'

def welcome_page():
    st.title("Welcome to TypoGenie! | \u0c38\u0c4d\u0c35\u0c3e\u0c17\u0c24\u0c02")
    st.markdown("""
        <h4 style='text-align: center;'>AI-Powered Telugu Text Generation</h4>
        <p style='text-align: center;'>Generate creative Telugu text with ease!</p>
    """, unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Login | \u0c32\u0c3e\u0c17\u0c3f\u0c28\u0c4d"):
            st.session_state['page'] = 'login'
            st.rerun()
    with col2:
        if st.button("Sign Up | \u0c38\u0c48\u0c28\u0c4d \u0c05\u0c2a\u0c4d"):
            st.session_state['page'] = 'signup'
            st.rerun()

def main():
    page = st.session_state.get('page', 'welcome')
    if page == 'welcome':
        welcome_page()
    elif page == 'login':
        login_page()
    elif page == 'signup':
        signup_page()
    elif page == 'home':
        home_page()
    else:
        st.error('Unknown page!')

if __name__ == "__main__":
    main()