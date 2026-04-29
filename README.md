# ⚽ ScoutIA Chile

Proyecto de scouting de jugadores de fútbol utilizando Inteligencia Artificial, LLM y técnicas de RAG (Retrieval-Augmented Generation).

---

## 📌 Descripción

Este proyecto fue desarrollado por Jason Sánchez y tiene como objetivo apoyar a clubes de fútbol en la identificación y análisis de jugadores mediante el uso de inteligencia artificial.

El sistema permite analizar jugadores de forma automática y generar recomendaciones basadas en datos reales, ayudando a reducir la subjetividad del scouting tradicional.

---

## 🎯 Funcionalidades

- Análisis automático de jugadores con IA
- Recomendación de jugadores según criterios
- Uso de datos estructurados (JSON)
- Implementación de RAG para mejorar respuestas
- Generación de análisis tipo scout profesional

---

## 🧠 Tecnologías utilizadas

- Python
- OpenAI (vía GitHub Models)
- dotenv
- JSON (base de datos)
- Visual Studio Code

---

## 📂 Estructura del proyecto


scout-ia/
│
├── data/
│ └── jugadores.json
│
├── src/
│ └── main.py
│
├── .env
├── README.md


---

## ⚙️ Instalación

1. Clonar el repositorio:

git clone <url-del-repo>
cd scout-ia


2. Crear entorno virtual:

python -m venv venv
venv\Scripts\activate


3. Instalar dependencias:

pip install openai python-dotenv


---

## 🔑 Configuración

Crear archivo `.env` en la raíz del proyecto:


GITHUB_TOKEN=tu_token_aqui


⚠️ No subir este archivo a GitHub.

---

## ▶️ Ejecución

Ejecutar el proyecto con:


python src/main.py


---

## 🔄 Flujo del sistema

1. Se cargan los datos de jugadores desde un archivo JSON  
2. El usuario realiza una consulta  
3. El sistema filtra jugadores relevantes (RAG)  
4. Se construye un contexto con esa información  
5. El modelo de IA genera una respuesta  
6. Se muestra el resultado en consola  

---

## 🤖 Uso de IA

El sistema utiliza modelos de lenguaje (LLM) para analizar jugadores y generar recomendaciones en lenguaje natural.

Además, se implementa RAG para mejorar la precisión, utilizando datos reales en lugar de depender solo del modelo.

---

## 📈 Mejoras futuras

- Implementar búsqueda con FAISS (vectorial)
- Crear interfaz web
- Conectar APIs reales de fútbol
- Agregar más métricas de jugadores

---

## 👨‍💻 Autor

Desarrollado por Jason Sánchez


