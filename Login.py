import streamlit as st
import streamlit_authenticator as stauth
import yaml
from yaml.loader import SafeLoader

def login_page():
    # Back to welcome button
    if st.button("← Go Back | వెనుకకు వెళ్లండి"):
        st.session_state['page'] = 'welcome'
        st.rerun()
    
    # Load hashed credentials
    with open('config.yaml', 'r', encoding='utf-8') as file:
        config = yaml.load(file, Loader=SafeLoader)

    authenticator = stauth.Authenticate(
        config['credentials'],
        config['cookie']['name'],
        config['cookie']['key'],
        config['cookie']['expiry_days']
    )

    name, authentication_status, username = authenticator.login('Login | లాగిన్', location='main')

    if authentication_status:
        st.success(f"Welcome {name}! | స్వాగతం {name}!")
        st.session_state['page'] = 'home'
        st.rerun()
        authenticator.logout('Logout | లాగ్ అవుట్', 'sidebar')
    elif authentication_status is False:
        st.error('Error: Wrong password or username | తప్పు: తప్పు పాస్వర్డ్ లేదా యూజర్ నేమ్')
    elif authentication_status is None:
        st.warning('Please login | లాగిన్ చేయండి')