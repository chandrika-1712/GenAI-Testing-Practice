from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
import streamlit as st
from dotenv import load_dotenv
load_dotenv()
model=ChatGroq(model="openai/gpt-oss-20b")
# history=[]
# while True:
#   query=input("Enter your prompt here:")
#   if query.lower()=='exit':
#     break
#   history.append(query)
#   prompt=[{'role': 'user', 'content': query}]
#   result=model.invoke(history)
#   history.append(result)
#   print('Ai:',result.content)

# Streamlit UI
st.title("AI Q&A ChatBot")
st.write("My QnA bot is powered by Groq and LangChain. You can ask any question and get an answer from the AI model.")
query = st.chat_input("Enter your prompt here:")

if query:
   result = model.invoke([{'role': 'user', 'content': query}])
   st.chat_message("user").write(query)
   st.chat_message("assistant").write(result.content)
   st.session_state.history.append({"role": "user", "content": query})