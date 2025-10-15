# 📚 LangChain Study Project – RAG + Streamlit Chat App

This repository is created for **study purposes** while learning how to build a **RAG (Retrieval-Augmented Generation)** application using **LangChain, ChromaDB, and Streamlit**.

The goal of this project is to **index an Obsidian vault (Markdown notes)** into a vector database and interact with it through a simple chat interface.

---

## Features

- ✅ Ingest Markdown (.md) files from an Obsidian vault
- ✅ Split content into chunks and generate embeddings
- ✅ Store and persist embeddings using **ChromaDB**
- ✅ Simple **Streamlit chat UI (`app.py`)** to query your notes
- ✅ Educational and easy-to-read structure (meant for learning, not production)

---

## Installation

```bash
git clone <your-repo-url>
cd <your-repo-folder>
pip install -r requirements.txt
```
---

## Ingest Your Vault

Before running the chat app, you need to ingest your vault into the vector database.

```bash
python ingest_vault.py --vault "C:/path/to/your/ObsidianVault"
```

---

## Run the Chat App

After ingestion is completed, launch the Streamlit UI:
```bash
streamlit run app.py
```

## Notes
This project is meant for learning and experimentation.

Code is intentionally clean and modular so you can extend it later (e.g., adding tools, agent logic, incremental updates).

Tested with Obsidian Markdown vaults, but works with any folder of .md files.