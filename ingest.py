import os
from langchain_community.document_loaders import PyPDFLoader, DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

# Configuración
DOCS_PATH = "docs"
DB_PATH = "vectorstore"

def ingest_docs():
    # 1. Crear carpeta de documentos si no existe
    if not os.path.exists(DOCS_PATH):
        os.makedirs(DOCS_PATH)
        print(f"Carpeta '{DOCS_PATH}' creada. Por favor, añade tus archivos PDF o TXT ahí.")
        return

    # 2. Cargar documentos
    print("Cargando documentos...")
    loader = DirectoryLoader(DOCS_PATH, glob="./*.pdf", loader_cls=PyPDFLoader)
    # También podemos cargar archivos de texto
    text_loader = DirectoryLoader(DOCS_PATH, glob="./*.txt", loader_cls=TextLoader)
    
    documents = loader.load() + text_loader.load()
    
    if not documents:
        print("No se encontraron documentos en la carpeta 'docs'.")
        return

    # 3. Dividir texto en fragmentos (chunks)
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    splits = text_splitter.split_documents(documents)
    print(f"Documentos divididos en {len(splits)} fragmentos.")

    # 4. Crear embeddings locales (No requiere API)
    print("Generando embeddings locales (esto puede tardar la primera vez)...")
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

    # 5. Guardar en la base de datos vectorial
    vectorstore = Chroma.from_documents(
        documents=splits,
        embedding=embeddings,
        persist_directory=DB_PATH
    )
    print(f"Proceso completado. Base de datos guardada en '{DB_PATH}'.")

if __name__ == "__main__":
    ingest_docs()
