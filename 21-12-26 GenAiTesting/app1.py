#step1: import langchain and their required function
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import streamlit as st

#step2: use dotenv
load_dotenv()

#step3: mention the model name(openai model name)
model = ChatGroq(
    model="openai/gpt-oss-20b",   
)

# #step4:supply prompt
# prompt= st.text_input("Enter your prompt here")
# #step5: show result
# result=model.invoke(prompt)
# if st.button("Submit"):
#   st.write(result.content)
li=[]
while True:
  prompt=input("You:")
  li.append(prompt)
  result=model.invoke(li)
  li.append(result)
  print(result.content)
