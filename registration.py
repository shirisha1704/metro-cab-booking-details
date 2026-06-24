import streamlit as st
st.title("student registration page")
name=st.text_input("Full name")
email=st.text_input("Enter Email") 
mobile=st.text_input("Mobile Number")
course=st.selectbox("Select Course",
                    ["python","java","c"])

if st.button("registration"):
   if not name or not email or not mobile:
       st.warning("please fill all the details")
   else:
       st.success("registration done!")
