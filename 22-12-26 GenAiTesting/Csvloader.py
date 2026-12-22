#text loader langchain
#step1:import text loader from langchain.document_loaders
from langchain_community.document_loaders import CSVLoader

#step 2:text loader-
loader=CSVLoader("SampleSuperstore.csv")

#step 3:upload the file
result=loader.load()

#step 4:show the file content
print(type(result))
print(len(result))
print(result[0].page_content)