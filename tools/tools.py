from langchain.tools import tool
import spacy


@tool
def extract_keywords_spacy(query: str):
    """
    Extrae sustantivos y nombres propios usando spaCy
    """
    nlp = spacy.load("es_core_news_sm")
    doc = nlp(query)
    
    keywords = []
    
    # Sustantivos (NOUN) y nombres propios (PROPN)
    for token in doc:
        if token.pos_ in ['NOUN', 'PROPN'] and not token.is_stop and len(token.text) >= 3:
            keywords.append(token.text.lower())
    
    return list(set(keywords))



@tool
def rag_search(keywords: str) -> str:
    """
    Realiza búsqueda semántica en la base de datos vectorial usando palabras clave.
    
    Args:
        keywords: Palabras clave separadas por comas para la búsqueda semántica
    
    Returns:
        Resultados relevantes de la base de datos
    """
    # Aquí implementarías tu búsqueda RAG real
    # Por ejemplo con ChromaDB, Pinecone, FAISS, etc.
    
    # Simulación de búsqueda RAG
    keyword_list = [k.strip() for k in keywords.split(',')]
    
    # Ejemplo de integración con vector store:
    """
    from langchain.vectorstores import Chroma
    from langchain.embeddings import OpenAIEmbeddings
    
    vectorstore = Chroma(
        persist_directory="./chroma_db",
        embedding_function=OpenAIEmbeddings()
    )
    
    # Búsqueda usando las keywords
    query_embedding = " ".join(keyword_list)
    results = vectorstore.similarity_search(query_embedding, k=5)
    
    return "\n\n".join([doc.page_content for doc in results])
    """
    
    return f"Resultados RAG para keywords: {keywords}\n[Aquí irían los documentos relevantes de tu base vectorial]"