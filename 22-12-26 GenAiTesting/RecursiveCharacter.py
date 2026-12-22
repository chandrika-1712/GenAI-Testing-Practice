# #1.import RecursiveCharactertextSplitter
# from langchain_text_splitters import (RecursiveCharacterTextSplitter,Language)
# from langchain_community.document_loaders import TextLoader
# # import streamlit as st
# # loader=TextLoader("campus_guidelines.txt")
# # text=loader.load()
# # #2.set the parameter of textchunker
# splitter = RecursiveCharacterTextSplitter(
#     chunk_size=1000,
#     chunk_overlap=200
# )

# #3.supply your test in textchunker
# results= splitter.split_documents(text)
# st.write(results)

# 4.show your data
#  for i, text in enumerate(texts):
#     print(f"Chunk {i + 1}: {text}")


# Step 1: Import libraries
from langchain_text_splitters import (
    RecursiveCharacterTextSplitter,
    Language
)

# Step 2: Create Python-specific text splitter
splitter = RecursiveCharacterTextSplitter.from_language(
    language=Language.PYTHON,
    chunk_size=25,
    chunk_overlap=10
)

# Step 3: Python source code
text = """
class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade

    def get_details(self):
        return self.name

    def is_passing(self):
        return self.grade >= 6.0

# Example usage
student1 = Student("Aarav", 20, 8.2)
print(student1.get_details())

if student1.is_passing():
    print("The student is passing.")
else:
    print("The student is not passing.")
"""

# Step 4: Split the Python code
result = splitter.split_text(text)

# Step 5: Display chunks
for i, chunk in enumerate(result):
    print(f"Chunk {i+1}:")
    print(chunk)
    print("-------------------")