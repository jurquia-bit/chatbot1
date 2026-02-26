# Local AI Chatbot (No API) 🤖

Este proyecto es un chatbot de inteligencia artificial que utiliza la técnica **RAG (Retrieval-Augmented Generation)** para responder preguntas basadas en tu propia documentación.

## 🚀 Requisitos
- Python 3.10 o superior.
- Espacio en disco para los modelos (aprox. 5-10 GB).
- RAM mínima de 8GB (preferible 16GB).

## 🛠️ Instalación

1. **Crear entorno virtual:**
   ```bash
   python -m venv venv
   .\venv\Scripts\activate
   ```

2. **Instalar dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

## 📖 Uso

### Paso 1: Preparar la información
Coloca todos tus archivos `.pdf` y `.txt` en la carpeta `docs/`.

### Paso 2: Entrenar el cerebro local
Ejecuta el script de ingesta para que la IA lea y procese tus documentos:
```bash
python ingest.py
```

### Paso 3: Iniciar el Chatbot
Lanza la interfaz visual:
```bash
streamlit run app.py
```

## 🧠 Componentes Técnicos
- **LLM:** GPT4All (Mistral OpenOrca) ejecutándose localmente.
- **Embeddings:** Sentence Transformers (`all-MiniLM-L6-v2`) para vectorización local.
- **Vector Store:** ChromaDB para almacenamiento y búsqueda rápida.
- **Orquestación:** LangChain.
- **Interfaz:** Streamlit con diseño premium.

---
*Desarrollado con ❤️ por Antigravity*
