#document upload

#text file
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

loader=TextLoader("campus_guidelines.txt")
res=loader.lazy_load()

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=20
)

chunks=text_splitter.split_documents(res)
print(len(chunks))
print(chunks[0].page_content)
# for i in chunks:
#     print(i.page_content)

# #pdf file
# from langchain_community.document_loaders import PyPdfLoader
# loader=PyPdfLoader(file_name)
# res=loader.load()
# print(res)

# #csv file
# from langchain_community.document_loaders import CSVLoader
# loader=CSVLoader("file_name")
# res=loader.load()
# print(res)

# #directory
# from langchain_community.document_loaders import DirectoryLoader