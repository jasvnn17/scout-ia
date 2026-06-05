# ⚽ Scout-IA

Sistema inteligente de scouting de jugadores de fútbol utilizando IA generativa, RAG y memoria conversacional.

---

# 📌 Descripción

Scout-IA es un agente funcional desarrollado en Python que utiliza modelos de lenguaje (LLM) para analizar jugadores de fútbol y recomendar talentos según distintos criterios.

El sistema implementa:

* Retrieval Augmented Generation (RAG)
* Memoria conversacional
* Planificación de tareas
* Toma de decisiones adaptativa
* Orquestación de componentes IA

---

# 🚀 Tecnologías utilizadas

* Python 3.11
* OpenAI API
* LangChain
* python-dotenv
* JSON
* GitHub

---

# 🧠 Framework utilizado

Se utilizó LangChain para implementar la memoria conversacional y la gestión del contexto del agente.

También se utilizó OpenAI GPT-4o-mini como modelo principal para el razonamiento y generación de respuestas.

---

# 🔥 Funcionalidades del agente

El agente puede:

✅ Analizar jugadores individualmente
✅ Recomendar talentos Sub-20
✅ Detectar talento oculto
✅ Recomendar fichajes
✅ Mantener memoria conversacional
✅ Planificar tareas según prioridad
✅ Ajustar decisiones según el escenario seleccionado

---

# 🧠 Memoria implementada

El sistema utiliza memoria conversacional mediante:

```python id="op2bx7"
ConversationBufferMemory
```

Esto permite mantener continuidad en tareas prolongadas y recordar interacciones anteriores.

---

# ⚙️ Planificación del agente

El agente implementa planificación dinámica según la opción seleccionada por el usuario:

| Opción | Estrategia       |
| ------ | ---------------- |
| 1      | Scouting general |
| 2      | Talento joven    |
| 3      | Talento oculto   |
| 4      | Fichajes         |

Cada estrategia modifica:

* prioridad del análisis
* comportamiento del agente
* enfoque del razonamiento

---

# 🔄 Orquestación del sistema

Flujo general del agente:

1. Carga de datos JSON
2. Retrieval de jugadores
3. Construcción del contexto
4. Planificación de tareas
5. Recuperación de memoria
6. Llamada al modelo IA
7. Generación de respuesta
8. Guardado en memoria

---

# 📂 Estructura del proyecto

```bash id="2mr1cs"
scout-ia/
│
├── data/
│   └── jugadores.json
│
├── src/
│   ├── main.py
│   ├── memory.py
│   └── tools.py
│
├── .env
├── requirements.txt
└── README.md
```

---

# 📄 Descripción de archivos principales

## main.py

Archivo principal del agente.

Funciones:

* Carga de datos
* Retrieval RAG
* Planificación
* Integración con IA
* Generación de respuestas
* Gestión de memoria

---

## memory.py

Gestiona la memoria conversacional usando LangChain(codigo utlizado).

from langchain.memory import ConversationBufferMemory

memory = ConversationBufferMemory(
    memory_key="chat_history",
    return_messages=True
)
```

---

## tools.py

Herramienta auxiliar para búsqueda de jugadores(codigo utilizado).

import json

with open("data/jugadores.json", "r", encoding="utf-8") as file:
    jugadores = json.load(file)

def buscar_jugadores(posicion_buscada):

    resultados = []

    for jugador in jugadores:

        if jugador["posicion"].lower() == posicion_buscada.lower():

            resultados.append(jugador["nombre"])

    return resultados
```

---

# 💻 Requisitos previos

Antes de ejecutar el proyecto, instalar:

* Python 3.11 o superior
* pip
* Git

Descargas oficiales:

* Python: https://www.python.org/downloads/
* Git: https://git-scm.com/downloads

Verificar instalación:

```bash id="18bmmt"
python --version
pip --version
git --version
```

---

# ▶️ Cómo ejecutar el proyecto

## 1. Clonar repositorio

```bash id="9bg1ha"
git clone https://github.com/jasvnn17/scout-ia.git
```

---

## 2. Entrar al proyecto

cd scout-ia
```

---

## 3. Crear entorno virtual

python -m venv venv
```

---

## 4. Activar entorno virtual

### Windows


venv\Scripts\activate
```

### Linux / Mac

source venv/bin/activate
```

---

## 5. Instalar dependencias


pip install -r requirements.txt
```

---

# 📦 Dependencias utilizadas

Instalación manual utilizada durante el desarrollo:

pip install openai
pip install python-dotenv
pip install langchain==0.1.20
pip install langchain-community==0.0.38
```

---

# 📄 requirements.txt

Contenido recomendado:

openai
python-dotenv
langchain==0.1.20
langchain-community==0.0.38
numpy==1.26.4
```

---

## 6. Configurar variables de entorno

Crear archivo `.env` en la raíz del proyecto:

GITHUB_TOKEN=TU_TOKEN
```

---

## 7. Ejecutar proyecto

python src/main.py
```

---

# 📊 Ejemplos de uso

El sistema permite:

* Realizar scouting general
* Recomendar jugadores Sub-20
* Detectar talento oculto
* Recomendar fichajes
* Analizar rendimiento de jugadores

---

# 🏗️ Arquitectura del agente

El sistema utiliza una arquitectura modular basada en:

* Retrieval (RAG)
* LLM
* Memoria conversacional
* Planificación dinámica
* Orquestación IA

---

# 🧪 Evidencias de funcionamiento

El sistema fue probado mediante:

* Consultas de scouting
* Análisis de talento joven
* Recomendaciones automáticas
* Recuperación de contexto usando memoria

---

# 📚 Referencias

* LangChain. (2025). https://www.langchain.com/
* OpenAI. (2025). https://openai.com/
* Python Software Foundation. (2025). https://www.python.org/

---
