import streamlit as st
from landing import show_landing
from services.persistence.exercise_repository import get_or_create_user


def render_login_wall():
    if st.session_state.get("user_id") is not None:
        return True

    if not st.session_state.get("started"):
        show_landing()
        st.markdown("""
        <style>
        [data-testid="stMain"] { overflow: hidden; }
        .st-key-go { position: fixed; bottom: 24px; right: 40px;
                     z-index: 1000; width: auto !important; }
        </style>
        """, unsafe_allow_html=True)
        if st.button("Start session →", key="go", type="primary"):
            st.session_state.started = True
            st.rerun()
        return False

    st.markdown("### WELCOME! Please enter a username to start.")
    with st.form("login_form", clear_on_submit=False):
        username= st.text_input("Name(unique)",placeholder="unique name e.g. anjali verma")
        submit_button = st.form_submit_button("start session",width= "stretch")

    if submit_button:
        if not username:
            st.error("name cannot be empty.")
            return False
        
        user = get_or_create_user(username)

        st.session_state["username"]=user["username"]
        st.session_state["user_id"]=user["id"]

        st.rerun()
        return False