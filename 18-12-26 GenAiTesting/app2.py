#Step 1: langChain Framework
from langchain_openai import ChatOpenAI

from dotenv import load_dotenv
load_dotenv() #Loading the environment variables from .env file

#Step 2: LLM-->Api Key(openAI/Groq/Gemini/antropic/huggingface)
model = ChatOpenAI(model='gpt-4o', temperature=0.5, max_tokens=100) #Using the OpenAI API key to access the model

#prompt=[('system','behave like a javascript developer'),
# #('user','write a program to find the sum of first 10 natural numbers')] #list of tuples 

#prompt=[{'role':'system','content':'behave like a javascript developer'},
 #       {'role':'user','content':'write a program to sort elements in an array'}] #list dictionary 

#  input_prompt=input('Enter your prompt:')
# prompt=[{'role':'user','content':input_prompt}] #list dictionary

s_inp=input('Enter your system prompt:')
u_inp=input('Enter your user prompt:')
prompt=[{'role':'system','content':s_inp},{'role':'user','content':u_inp}]

result=model.invoke(prompt)
print(result.content)