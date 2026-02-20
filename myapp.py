import streamlit as st
import numpy as np
import pandas as pd

st.title("hello, Streamlit!")
st.write(":Streamlit:This is your first streamlit app")
st.text("lets get started")

#conditional logic with widgets

name=st.text_input("enter your name:")
if st.button("Submit"):
    st.success(f"hello, {name}!")

#Displaying Data and charts


df=pd.DataFrame(np.random.randn(10,2),columns=['A','B'])
st.line_chart(df)
st.bar_chart(df)


st.sidebar.title("Navigation")
st.image("https://i.pinimg.com/736x/32/24/51/322451805b3dc008c00a9a2dd95f64e1.jpg", caption="Sample Image")
st.video("https://www.youtube.com/watch?v=JwSS70SZdyM")



upload_file=st.file_uploader("Upload a csv", type='csv')
if upload_file:
    df=pd.read_csv(upload_file)
    st.dataframe(df)




st.header("This is header")
st.subheader("This is subheader")
st.markdown("**Bold**, *Italic*, `Code`, [Link](https://www.streamlit.io/)")
st.code("for i in range(5):print(i)", language='python')
st.text_input("Enter some text:")
st.text_area("Enter a longer text:")
st.number_input("Enter a number:", min_value=0, max_value=100)
st.slider("choose a range", 0, 100)
st.selectbox("select a fruit", ["Apple", "Banana", "Cherry"])
st.multiselect("choose toppings", ["Pepperoni", "Mushrooms", "Onions"])
st.radio("pick one", ["Option 1", "Option 2", "Option 3"])
st.checkbox("I agree to the teras")

with st.form("login_form"):
    username=st.text_input("Username")
    password=st.text_input("Password", type="password")
    submit=st.form_submit_button("Login")
    if submit:
        st.success(f"Welcome, {username}!")