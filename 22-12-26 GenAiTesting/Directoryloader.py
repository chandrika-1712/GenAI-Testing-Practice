
# Step 1: Import libraries
from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader

# Step 2: Load PDF files from directory
loader = DirectoryLoader(
    path="D:/chanduuu",
    glob="*.pdf",
    loader_cls=PyPDFLoader
)

# Step 3: Load documents
result = list(loader.lazy_load())

# Step 4: Display results
print("Type:", type(result))
print("Total PDF pages:", len(result))

# Step 5: Display first PDF page content
print(result[0].metadata)
# Step 5: Extract PDF content
# for i, document in enumerate(result):
#     print("\nPage Number:", i + 1)

#     # Extract actual text
#     print(document.page_content)

#     # Display metadata
#     print("Metadata:", document.metadata)
for i, document in enumerate(result[:4]):
    print("Page:", i + 1)
    print(document.page_content)