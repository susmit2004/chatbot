import os
import streamlit as st
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv(override=True)

def get_response(query):
    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0.5,
        groq_api_key=os.getenv("GROQ_API_KEY")
    )
    response = llm.invoke(query)
    return response.content

st.set_page_config(page_title="LangChain ChatBot", page_icon=":earth_americas:", layout="wide")

st.header("LangChain ChatBot")

input = st.text_input("Enter your query here", key="input")

submit = st.button("Submit")

if submit:
    if input:
        response = get_response(input)
        st.write(response)
    else:
        st.warning("Please enter a query first.")
