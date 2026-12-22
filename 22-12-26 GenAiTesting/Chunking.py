#1.import textchunker
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import TextLoader
import streamlit as st
loader=TextLoader("campus_guidelines.txt")
text=loader.load()
#2.set the parameter of textchunker
splitter = CharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

#3.supply your test in textchunker
results= splitter.split_documents(text)
st.write(results)

#4.show your data
# for i, text in enumerate(texts):
#     print(f"Chunk {i + 1}: {text}")
