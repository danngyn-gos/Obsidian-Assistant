import argparse
from langchain.document_loaders import DirectoryLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings
import os
from dotenv import load_dotenv

load_dotenv()

def ingest_vault(vault_path,
                 persist_path="chroma_db",
                 model_name="gpt-4o-mini"):
    if not os.path.exists(vault_path):
        raise ValueError(f"Vault path does not exist: {vault_path}")

    print(f"Loading notes from: {vault_path}")
    
    loader = DirectoryLoader(
        vault_path,
        glob="**/*.md",
        show_progress=True
    )
    docs = loader.load()
    print(f"Loaded {len(docs)} markdown files.")

    print("Splitting into chunks...")
    
    splitter = RecursiveCharacterTextSplitter(chunk_size=700, chunk_overlap=100)
    chunks = splitter.split_documents(docs)
    print(f"Created {len(chunks)} chunks.")

    print(f"Embedding using model: {model_name}")
    embeddings = OpenAIEmbeddings()

    print(f"Storing embeddings into Chroma at: {persist_path}")
    vectorstore = Chroma.from_documents(
        chunks,
        embeddings,
        collection_name="obsidian_vault",
        persist_directory=persist_path
    )

    vectorstore.persist()
    print("Done! Chroma DB saved.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Ingest an Obsidian vault into Chroma with embeddings.")
    parser.add_argument("--vault", type=str, required=True, help="Path to your Obsidian vault")
    parser.add_argument("--persist", type=str, default="chroma_db", help="Directory to store Chroma database")
    parser.add_argument("--model", type=str, default="gpt-4o-mini", help="Model name for OpenAi embeddings")

    args = parser.parse_args()
    ingest_vault(args.vault, args.persist, args.model)
