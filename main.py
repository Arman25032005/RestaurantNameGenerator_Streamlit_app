import streamlit as st
import langchain_helper
st.title('Restaurent Name Generator')

cuisine = st.sidebar.selectbox('Pick a Cuisine',('Indian','Maxican','Arabic','Europian','Russian','Chiniese'))

def generate_restaurant_name_and_items(cuisine):
    return{
        'restaurant_name': 'Curry Delight',
        'menu_items': 'samosa,paneer_tikka'
    }

if cuisine:
    response = langchain_helper.generate_restaurant_name_and_items(cuisine)
    st.header(response['restaurant_name'].strip())
    menu_items = response['menu_items'].split(",")
    st.write("**Menu Items**")