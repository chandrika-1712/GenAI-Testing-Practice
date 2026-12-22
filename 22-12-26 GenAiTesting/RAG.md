**RAG(Retreival Augmented Generation)**

limitations of genai based app:
1.personal data
2.local data
3.Realtime data

-RAG helps to retrieve data from our documents
**RAG Pipelines:**
----------------
document->LLM->output based on user query
1.Uploading document(text)
   PDF loader
   Web loader
   Excel
   Directory loader
2.Chunking(divides into parts)
  character text splitter
  Recursive character textsplitter
  semantic text splitter
  len based text splitter
----------------
  CharacterTextSplitter:
One separator
Uses the separator you provide. It may produce chunks larger than the target size.

RecursiveCharacterTextSplitter:
Multiple separators
Tries paragraph, line, word and character boundaries until the text is divided into appropriately sized chunks.
----------------
3.vector Embeddings(text->numerical)
  What is a vector?
    A vector is an ordered list of numerical values.
    "I love programming"
    [0.21, 0.85, 0.42, 0.67]
4.Semantic search
 search technique that understands meaning and intent rather than only for exact matching words
5.Retrieval
