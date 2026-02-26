from gpt4all import GPT4All
MODEL_NAME = "mistral-7b-openorca.Q4_0.gguf"
print(f"Iniciando descarga/carga del modelo {MODEL_NAME}...")
model = GPT4All(model_name=MODEL_NAME, allow_download=True)
print("Modelo cargado exitosamente.")
tokens = model.generate("Hola, ¿cómo estás?", max_tokens=20)
print(tokens)
