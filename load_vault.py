from langchain.document_loaders import DirectoryLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import Chroma
from langchain_ollama import OllamaEmbeddings

# 1. Load your Obsidian vault
loader = DirectoryLoader(
    "C:\\Users\\daoqu\\Documents\\Learning",
    glob="**\\*.md",  # only markdown notes
    show_progress=True
)
docs = loader.load()

# 2. Split text
splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
chunks = splitter.split_documents(docs)

# 3. Embed and store
embeddings = OllamaEmbeddings(
    model="llama3"
)
vectorstore = Chroma.from_documents(
    chunks,
    embeddings,
    collection_name="obsidian_vault",
    persist_directory="chroma_db_llama"
)

vectorstore.persist()