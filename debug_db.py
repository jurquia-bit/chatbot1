from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

DB_PATH = "vectorstore"
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
vectorstore = Chroma(persist_directory=DB_PATH, embedding_function=embeddings)

print(f"Buscando documentos en el índice...")
# Simulamos una búsqueda muy amplia
results = vectorstore.similarity_search("contenido general de los documentos", k=3)

if not results:
    print("ERROR: La base de datos está vacía.")
else:
    print(f"Encontrados {len(results)} fragmentos relevantes.")
    for i, doc in enumerate(results):
        print(f"\n--- Fragmento {i+1} (Fuente: {doc.metadata.get('source')}) ---")
        print(doc.page_content[:200] + "...")
