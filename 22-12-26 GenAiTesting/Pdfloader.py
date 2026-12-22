#text loader langchain
#step1:import text loader from langchain.document_loaders
from langchain_community.document_loaders import PyPDFLoader
import streamlit as st

#step 2:text loader-
loader=PyPDFLoader("syllabus.pdf")

#step 3:upload the file
result=loader.load()

#step 4:show the file content
# print(type(result))
# print(len(result))
# print(result[0].page_content)
st.write(type(result))
st.write(len(result))
st.write(result)