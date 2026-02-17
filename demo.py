import streamlit as st
import pandas as pd
import numpy as np

st.title("Hello, Streamlit !")
st.write(":streamlit: This is your first streamlit app")
st.text("Let's get started")

# # # name = st.text_input("enter your name: ")
# # # if st.button("greet"):
# # #     st.success(f"hello, {name}!")

# # df = pd.DataFrame(np.random.randn(10,2), columns = ['A','B'])
# # st.line_chart(df)
# # st.bar_chart(df)

# # st.sidebar.title("Navigation")
# # st.video("https://youtu.be/8aWkhSUlvVE?si=e2zkmadcopfB5dZs")

# # # Read CSV
# # upload_file = st.file_uploader("Upload your CSV file", type="csv")
# # if upload_file:
# #     df = pd.read_csv(upload_file)
# #     st.dataframe(df)

# # st.title("GENERATIVE AI")
# # st.header("streamlit")
# # st.subheader("basic program")
# # st.markdown("**Bold Text**, *Italic*,`Code`,[link](https://streamlit.io)")
# # st.code("for i in range(5):print(i)", language="python")

# st.text_input("What's your name?")
# st.text_area("Write something...")
# st.number_input("Pick a number:",min_value=0,max_value=100)
# st.slider("Choose a range",0,100)
# st.selectbox("Select a fruit",["Apple","Banana","Mango"])
# st.multiselect("Choose toppings",["Cheese","Tomato","Olives"])
# st.radio("Pick one",["Option A","Option B"])
# st.checkbox("I agree to the terms")

# if st.button("click me"):
#     st.success("Button Clicked!")

# if st.checkbox("Show Details"):
#     st.info("here are more details!")

# option = st.radio("choose view:",["show Chart", "show table"])
# if option == "show Chart":
#     st.write("chart would appear here")
# else:
#     st.write("table would appeare here")

with st.form("registration_form"):
    
    username = st.text_input("Full Name")
    password = st.text_input("Password", type="password")
    submitted = st.form_submit_button("login")

if submitted:
    st.success(f"welcome,{username}!")