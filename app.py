import streamlit as st
import os
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.llms import GPT4All
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate

# Configuración de la página
st.set_page_config(page_title="Personal Doc-AI", page_icon="🤖", layout="wide")

# Estilo Premium
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
        color: #ffffff;
    }
    .stTextInput > div > div > input {
        background-color: #262730;
        color: white;
        border-radius: 10px;
    }
    .stButton>button {
        width: 100%;
        border-radius: 20px;
        background-color: #ff4b4b;
        color: white;
        font-weight: bold;
        transition: 0.3s;
    }
    .stButton>button:hover {
        background-color: #ff3333;
        transform: scale(1.02);
    }
    .chat-bubble {
        padding: 15px;
        border-radius: 15px;
        margin-bottom: 10px;
        max-width: 80%;
    }
    .user-bubble {
        background-color: #2b5c8a;
        margin-left: auto;
    }
    .bot-bubble {
        background-color: #3d3d3d;
        margin-right: auto;
    }
    </style>
""", unsafe_allow_html=True)

# Rutas
DB_PATH = "vectorstore"
# Usamos el nombre exacto verificado de Phi-3 para evitar errores 404
MODEL_NAME = "Phi-3-mini-4k-instruct.Q4_0.gguf" 

@st.cache_resource
def load_llm():
    # Cargamos el nuevo modelo ligero
    return GPT4All(model=MODEL_NAME, device='cpu', allow_download=True)

@st.cache_resource
def load_vectorstore():
    if os.path.exists(DB_PATH):
        embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
        return Chroma(persist_directory=DB_PATH, embedding_function=embeddings)
    return None

# Sidebar
with st.sidebar:
    st.title("⚙️ Configuración")
    st.info("Este chatbot tiene MEMORIA de conversación y funciona 100% local.")
    if st.button("🗑️ Borrar Historial"):
        st.session_state.messages = []
        st.rerun()

st.title("🤖 Chatbot con Memoria Local")
st.subheader("Analizando tus documentos de forma privada")

# Inicializar historial de chat
if "messages" not in st.session_state:
    st.session_state.messages = []

# Cargar componentes
vectorstore = load_vectorstore()
llm = load_llm()

if vectorstore is None:
    st.warning("⚠️ No se encontró la base de datos vectorial.")
else:
    from langchain.chains import ConversationalRetrievalChain
    from langchain.memory import ConversationBufferMemory

    # Configurar la memoria de LangChain
    if "memory" not in st.session_state:
        st.session_state.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True,
            output_key="answer"
        )

# Configurar la cadena conversacional
    from langchain.chains import ConversationalRetrievalChain
    from langchain.memory import ConversationBufferMemory
    from langchain.prompts import PromptTemplate

    # Prompt más natural y menos restrictivo
    custom_template = """Eres un asistente de oficina amable. Tu objetivo es ayudar al usuario a entender sus documentos.
    
    HISTORIAL DE CHAT:
    {chat_history}
    
    DOCUMENTO(S) ENCONTRADO(S):
    {context}
    
    PREGUNTA: {question}
    
    INSTRUCCIONES:
    - Responde de forma clara y amable en español.
    - Si la información es sobre un reclamo, explica qué se está reclamando.
    - No repitas la pregunta. No uses etiquetas como 'Response:' o 'Analista:'.
    - Si no está en el texto, ofrece una respuesta general educada.
    
    RESPUESTA:"""
    
    QA_PROMPT = PromptTemplate(
        template=custom_template, 
        input_variables=["context", "chat_history", "question"]
    )

    if "memory" not in st.session_state:
        st.session_state.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True,
            output_key="answer"
        )

    qa_chain = ConversationalRetrievalChain.from_llm(
        llm=llm,
        retriever=vectorstore.as_retriever(search_kwargs={"k": 5}),
        memory=st.session_state.memory,
        return_source_documents=True,
        combine_docs_chain_kwargs={"prompt": QA_PROMPT},
        verbose=False
    )

    # Mostrar mensajes previos con burbujas mejoradas
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Entrada de chat
    if prompt := st.chat_input("Escribe tu duda aquí (ej: '¿De qué trata el reclamo?')"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Leyendo tus documentos..."):
                # Obtener respuesta
                response = qa_chain.invoke({"question": prompt})
                full_answer = response["answer"]
                
                # --- LIMPIEZA AGRESIVA DE TEXTO ---
                # Eliminar etiquetas generadas por el modelo Phi-3
                for label in ["RESPUESTA:", "Respuesta:", "Response:", "Analista:", "Analyst:", "[response]"]:
                    if label in full_answer:
                        full_answer = full_answer.split(label)[-1]
                
                # Eliminar párrafos repetidos (común en modelos pequeños)
                lines = [line.strip() for line in full_answer.split('\n') if line.strip()]
                unique_lines = []
                for line in lines:
                    if line not in unique_lines:
                        unique_lines.append(line)
                
                clean_answer = "\n\n".join(unique_lines).strip()
                
                # Si la respuesta queda vacía o muy corta por error
                if len(clean_answer) < 5:
                    clean_answer = "Lo siento, no pude procesar una respuesta clara. ¿Podrías intentar preguntarme de otra forma?"

                st.markdown(clean_answer)
                st.session_state.messages.append({"role": "assistant", "content": clean_answer})
