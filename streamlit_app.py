import streamlit as st

# HEADER
st.title("My Application")

col1, col2, col3 = st.columns(3)

with col1:
    st.write("Home")

with col2:
    st.write("About")

with col3:
    st.write("Contact")

st.divider()

# MAIN CONTENT / BODY
st.header("Main Content")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Input Section")
    st.text_input("Enter Name")

with col2:
    st.subheader("Output Section")
    st.write("Output will appear here")

st.divider()

# FOOTER
col1, col2, col3 = st.columns(3)

with col1:
    st.write("About Us")

with col2:
    st.write("Contact Us")

with col3:
    st.write("© 2027 My Application")
