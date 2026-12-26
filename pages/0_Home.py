import streamlit as st

from app_model.session import require_login

require_login()

st.title("CST1510 Data App")
st.success(f"You are logged in as {st.session_state['username']}.")
st.write("Choose a dataset or tool from the menu on the left.")
