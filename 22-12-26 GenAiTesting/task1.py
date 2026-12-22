#Task :Create a gen ai model using ChatPromptTempltae and deploye over streamlit include a dropdown
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
import streamlit as st
load_dotenv()
model=ChatGroq(model="openai/gpt-oss-20b")
places=st.selectbox("Select a place",["Goa","Paris","Maldives"])
template=ChatPromptTemplate([('system','You are a tourist expert'),('user','Explain about the {place}')])
prompt=template.invoke({'place':places})
res=model.invoke(prompt)
if st.button('submit'):
  st.write(res.content)

