#vector Embedding
#step 1:import Embedding model  
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings

#step 2:set the parameter of embedding model
embeddings=HuggingFaceEmbeddings(
  model="sentence-transformers/all-MiniLM-L6-v2",
)
#step 3:supply your text in embedding module
text="My name is Chandrika"
#step 4:show the result
result=embeddings.embed_query(text)
print(result)