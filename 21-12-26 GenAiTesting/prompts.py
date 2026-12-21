from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
import streamlit as st
from dotenv import load_dotenv
load_dotenv()
model=ChatGroq(model="openai/gpt-oss-20b")
# prompt2=[]#list of dictionaries
# prompt3=prompt_template
# prompt4=Dynamic prompt

# prompt1=[('system', 'You are a Java developer.'), 
#          ('user', 'Write a program to sort an array')]#list of tuples

# prompt2=[{'role': 'system', 'content': 'You are a Java developer.'},
#          {'role': 'user', 'content': 'Write a program to sort an array'}]#list of dictionaries

while True:
  query=input("Enter your prompt here:")
  prompt3=[{'role': 'user', 'content': query}]
  result=model.invoke(prompt3)
  print(result.content)

# prompt4=Dynamic prompt
# history=[]
# while True:
#   query=input("Enter your prompt here:")
#   history.append(query)
#   result=model.invoke(history)
#   history.append(result)
#   print(history)

# prompt3=Chatprompttemplate
template1 =ChatPromptTemplate(([('system', 'You are a Programmer.'), 
                            ('user', 'Write a program to sort an array in {language}')]))

template2=ChatPromptTemplate(([('system', 'Behave like a {language} developer.'), 
                            ('user', 'Write a program on {topic}')]))

template3=ChatPromptTemplate(([('system', 'You are a translator and please translate that text to {language}'), 
                            ('user','{query}')]))

template4=ChatPromptTemplate([('user', 'You are a essay writer and please write an essay on {animal} in {number} of lines.')]) 

#dropdown using streamlit
# choice=st.selectbox("Select a language", ["telugu", "hindi", "english","korean"])
animals =st.selectbox("Select a animal", ["dog", "cat", "cow","lion"])
lines=st.selectbox("Select no of lines",["1","2","3","4"])
#inp=st.text_input("Enter your prompt here:")
prompt=template4.invoke({'animal': animals,'number': lines})
res=model.invoke(prompt)
if st.button('submit'):
  st.write(res.content)


