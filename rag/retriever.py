from langchain.vectorstores import Chroma
from langchain import hub
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain.chains.retrieval import create_retrieval_chain
from langchain.chains.history_aware_retriever import create_history_aware_retriever
from langchain.chains.combine_documents import create_stuff_documents_chain
# from langchain_ollama import OllamaEmbeddings, ChatOllama


def run_llm(query: str, history):
    
    embeddings = OpenAIEmbeddings()
    vectorstore = Chroma(
        collection_name="obsidian_vault",   # Must match the original name
        embedding_function=embeddings,
        persist_directory="chroma_db"       # Path to your saved database folder
    )
    # Get prompts from langchain hub
    retrieval_qa_chat_prompt = hub.pull("langchain-ai/retrieval-qa-chat")
    rephrase_prompt = hub.pull("langchain-ai/chat-langchain-rephrase")
    
    llm = ChatOpenAI(
        temperature=0,
        model="gpt-4o-mini",
    )

    stuff_document_chain = create_stuff_documents_chain(
        llm=llm,
        prompt=retrieval_qa_chat_prompt

    )

    history_aware_retriever = create_history_aware_retriever(
        llm=llm,
        retriever=vectorstore.as_retriever(search_kwargs={"k": 5}),
        prompt=rephrase_prompt
    )

    retrieval_chain = create_retrieval_chain(
        retriever=history_aware_retriever,
        combine_docs_chain=stuff_document_chain
    )
    
    result = retrieval_chain.invoke({
        "input": query,
        "chat_history": history
    })
    
    new_result = {
        "input": query,
        "answer": result['answer'],
        "source_documents": result['context']
    }
    # print(new_result)
    return new_result


if __name__ == "__main__":
    run_llm("What is the Markov Chain equation?", [])