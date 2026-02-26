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

## 📖 Uso y Portabilidad

Si descargas este proyecto en una nueva computadora, sigue estos pasos para activarlo:

### Paso 1: Preparar el entorno
Instala las dependencias necesarias:
```bash
pip install -r requirements.txt
```

### Paso 2: Documentos y Cerebro (RAG)
1. Coloca tus archivos `.pdf` o `.txt` en la carpeta `docs/`.
2. Ejecuta el script de "ingesta". Esto procesará tus documentos y creará la base de datos local (`vectorstore`) necesaria para que la IA pueda responder:
```bash
python ingest.py
```
> [!NOTE]
> La carpeta `vectorstore` no se sube a GitHub por seguridad y peso, por lo que siempre debes ejecutar este paso al cambiar de PC o añadir nuevos documentos.

### Paso 3: Iniciar el Chatbot
Lanza la interfaz visual:
```bash
streamlit run app.py
```
> [!TIP]
> La primera vez que lo inicies, el sistema descargará automáticamente el modelo de IA (**Phi-3**) si no lo encuentra. Esto puede tardar unos minutos dependiendo de tu conexión.

## 🧠 Componentes Técnicos
- **LLM:** GPT4All (Phi-3 Mini) descargado automáticamente al inicio.
- **Embeddings:** HuggingFace (`all-MiniLM-L6-v2`) para vectorización local.
- **Vector Store:** ChromaDB (Almacenamiento local persistente).
- **Orquestación:** LangChain.
- **Interfaz:** Streamlit con diseño premium.

---
*Desarrollado con ❤️ para un entorno 100% privado y local.*
