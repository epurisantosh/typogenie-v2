import streamlit as st
import yaml
import streamlit_authenticator as stauth
from yaml.loader import SafeLoader

def signup_page():
    st.title("Sign Up | సైన్ అప్")
    
    # Back to welcome button
    if st.button("← Go Back | వెనుకకు వెళ్లండి"):
        st.session_state['page'] = 'welcome'
        st.rerun()
    
    # Load existing config
    with open('config.yaml', 'r', encoding='utf-8') as file:
        config = yaml.load(file, Loader=SafeLoader)

    # Simple sign-up form
    new_username = st.text_input("Username | యూజర్ నేమ్")
    new_name = st.text_input("Full Name | మీ పేరు")
    new_password = st.text_input("Password | పాస్వర్డ్", type='password')

    if st.button("Sign Up | సైన్ అప్"):
        if new_username in config['credentials']['usernames']:
            st.warning("Username already exists | ఈ యూజర్ నేమ్ ఇప్పటికే ఉంది.")
        else:
            hashed_pw = stauth.Hasher([new_password]).generate()[0]
            config['credentials']['usernames'][new_username] = {
                'name': new_name,
                'password': hashed_pw
            }
            # Save updated config
            with open('config.yaml', 'w', encoding='utf-8') as file:
                yaml.dump(config, file, default_flow_style=False, allow_unicode=True)
            st.success("Sign up completed! Please login now. | సైన్ అప్ పూర్తయింది! ఇప్పుడు లాగిన్ చేయండి.")
            st.session_state['page'] = 'login'
            st.rerun()