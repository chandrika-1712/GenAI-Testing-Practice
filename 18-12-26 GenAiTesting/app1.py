#step 1: language framework (langchain)
from langchain_openai import ChatOpenAI
import streamlit as st
from dotenv import load_dotenv
load_dotenv()

#step 2:LLM-> api key(openai)
model=ChatOpenAI(model_name="gpt-4o", temperature=0.7,max_tokens=100)

#step 3: User query(prompt)
prompt=st.text_input("Enter your query: ")
if st.button("Submit"):
   result=model.invoke(prompt)
   st.write(result.content)


