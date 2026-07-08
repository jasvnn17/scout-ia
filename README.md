# ⚽ Scout-IA

## Sistema inteligente de scouting de jugadores de fútbol utilizando IA generativa, RAG, memoria conversacional y observabilidad.

---

# 📌 Descripción

Scout-IA es un agente inteligente desarrollado en Python que utiliza modelos de lenguaje (LLM) para analizar jugadores de fútbol y generar recomendaciones deportivas.

El sistema permite realizar procesos de scouting utilizando información almacenada de jugadores, aplicando filtros según criterios deportivos y generando análisis mediante inteligencia artificial.

La solución implementa:

- Retrieval Augmented Generation (RAG).
- Memoria conversacional.
- Planificación dinámica.
- Toma de decisiones adaptativa.
- Observabilidad del agente.
- Registro de eventos mediante logs.
- Dashboard de monitoreo.

---

# 🚀 Tecnologías utilizadas

| Tecnología | Uso |
|---|---|
| Python 3.11 | Desarrollo del agente |
| OpenAI API | Modelo generativo GPT-4o-mini |
| LangChain | Gestión de memoria conversacional |
| Streamlit | Dashboard de monitoreo |
| Pandas | Procesamiento de datos |
| Matplotlib | Visualización gráfica |
| Psutil | Medición de uso de memoria |
| JSON | Almacenamiento de jugadores |
| JSONL | Registro de ejecuciones |
| python-dotenv | Gestión de variables de entorno |
| GitHub | Control de versiones |

---

# 🧠 Modelo de Inteligencia Artificial

El agente utiliza:

## GPT-4o-mini

Modelo encargado de:

- Analizar jugadores.
- Generar recomendaciones.
- Evaluar posibles fichajes.
- Crear conclusiones deportivas.

El modelo trabaja únicamente con la información recuperada desde la base de datos del sistema, reduciendo respuestas incorrectas o información inventada.

---

# 🔥 Funcionalidades del agente

Scout-IA permite:

✅ Analizar jugadores individualmente.

✅ Recomendar talentos Sub-20.

✅ Detectar talento oculto.

✅ Recomendar fichajes.

✅ Mantener memoria conversacional.

✅ Planificar análisis según prioridad.

✅ Recuperar información mediante RAG.

✅ Registrar métricas de rendimiento.

✅ Analizar comportamiento mediante dashboard.

---

# 🏗️ Arquitectura del agente

Flujo general:

```
Usuario
   ↓
Consulta
   ↓
Planificación del agente
   ↓
Retrieval de jugadores (RAG)
   ↓
Aplicación de filtros
   ↓
Construcción del contexto
   ↓
Memoria conversacional
   ↓
GPT-4o-mini
   ↓
Respuesta generada
   ↓
Registro de métricas y logs
```

---

# 🔎 Retrieval Augmented Generation (RAG)

El sistema utiliza recuperación aumentada de información para seleccionar jugadores antes de enviarlos al modelo generativo.

Proceso:

1. Carga de jugadores desde JSON.
2. Aplicación de filtros:
   - Posición.
   - Edad.
   - Rendimiento.
3. Construcción del contexto.
4. Envío del contexto al modelo IA.
5. Generación de recomendación.

---

# 🧩 Planificación dinámica del agente

El usuario puede seleccionar diferentes estrategias:

| Opción | Estrategia |
|---|---|
| 1 | Scouting general |
| 2 | Talento Sub-20 |
| 3 | Talento oculto |
| 4 | Fichajes recomendados |

Cada opción modifica:

- Prioridad del análisis.
- Objetivo del scouting.
- Criterios utilizados.

---

# 🧠 Memoria conversacional

La memoria se implementa mediante:

```
ConversationBufferMemory
```

Utilizando LangChain:

```python
from langchain.memory import ConversationBufferMemory

memory = ConversationBufferMemory(
    memory_key="chat_history",
    return_messages=True
)
```

Permite mantener contexto entre diferentes consultas del usuario.

---

# 📊 Sistema de observabilidad

Para la Evaluación Parcial N°3 se incorporaron métricas para evaluar el comportamiento del agente.

## Métricas implementadas

### ⏱️ Latencia

Mide el tiempo de respuesta del modelo.

Resultado obtenido:

```
Latencia promedio:
8.2 segundos
```

---

### 💾 Uso de memoria

Permite evaluar consumo de recursos.

Resultado obtenido:

```
Memoria promedio:
88.72 MB
```

---

### ✅ Consistencia

Evalúa respuestas generadas correctamente.

Resultado obtenido:

```
Consistencia:
100%
```

---

### ❌ Errores

Registra fallos durante la ejecución.

Resultado obtenido:

```
Errores:
0
```

---

# 📝 Sistema de logs y trazabilidad

El agente genera registros automáticos en:

```
logs/logs.jsonl
```

Cada ejecución almacena:

- Fecha.
- Consulta realizada.
- Estrategia seleccionada.
- Prioridad.
- Jugadores recuperados.
- Latencia.
- Modelo utilizado.
- Estado de respuesta.
- Errores detectados.

Ejemplo:

```json
{
"consulta":"Recomiéndame delanteros jóvenes",
"opcion":"4",
"jugadores_recuperados":5,
"latencia":6.9,
"modelo":"gpt-4o-mini",
"errores":0
}
```

---

# 📈 Dashboard de monitoreo

Se desarrolló un dashboard utilizando:

```
Streamlit
```

El dashboard permite visualizar:

- Total de ejecuciones.
- Latencia promedio.
- Uso de memoria.
- Cantidad de errores.
- Jugadores recuperados.
- Estado del agente.

Ejecutar:

```bash
streamlit run src/dashboard.py
```

Abrir en navegador:

```
http://localhost:8501
```

---

# 📂 Estructura del proyecto

```
scout-ia/

│
├── data/
│   └── jugadores.json
│
├── logs/
│   └── logs.jsonl
│
├── src/
│   │
│   ├── main.py
│   ├── memory.py
│   ├── tools.py
│   ├── logger.py
│   ├── metrics.py
│   └── dashboard.py
│
├── .env
├── requirements.txt
└── README.md
```

---

# 📄 Descripción de archivos

## main.py

Archivo principal del agente.

Funciones:

- Carga de datos.
- Recuperación RAG.
- Planificación.
- Integración con GPT-4o-mini.
- Memoria.
- Registro de métricas.

---

## memory.py

Administra la memoria conversacional mediante LangChain.

---

## tools.py

Contiene funciones auxiliares para búsqueda y filtrado de jugadores.

---

## logger.py

Gestiona los registros de ejecución del agente.

---

## metrics.py

Analiza:

- Latencia.
- Memoria.
- Consistencia.
- Errores.
- Patrones de ejecución.

---

## dashboard.py

Visualiza las métricas mediante Streamlit.

---

# 💻 Requisitos previos

Instalar:

- Python 3.11 o superior.
- pip.
- Git.

Verificar instalación:

```bash
python --version

pip --version

git --version
```

---

# ▶️ Instalación del proyecto

## 1. Clonar repositorio

```bash
git clone https://github.com/jasvnn17/scout-ia.git
```

---

## 2. Ingresar al proyecto

```bash
cd scout-ia
```

---

## 3. Crear entorno virtual

Windows:

```bash
python -m venv venv
```

Activar:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

---

# 📦 Instalación de dependencias

Ejecutar:

```bash
pip install -r requirements.txt
```

Archivo `requirements.txt`:

```txt
openai
python-dotenv
langchain==0.1.20
langchain-community==0.0.38
numpy==1.26.4
pandas
streamlit
psutil
matplotlib
```

---

# 🔐 Configuración de variables de entorno

Crear archivo:

```
.env
```

Agregar:

```env
GITHUB_TOKEN=TU_TOKEN
```

El archivo `.env` no debe ser publicado en GitHub.

---

# ▶️ Ejecución del agente

Ejecutar:

```bash
python src/main.py
```

Seleccionar estrategia:

```
1. Scouting general
2. Talento Sub-20
3. Talento oculto
4. Fichajes recomendados
```

---

# 🔒 Seguridad y uso responsable

El sistema incorpora:

- Protección de credenciales mediante variables de entorno.
- Validación de entradas.
- Control de errores.
- Restricción del modelo al contexto entregado.
- Evita generación de información no comprobada.

---

# 🔮 Mejoras futuras

Las mejoras propuestas para futuras versiones son:

## Implementación de embeddings

Permitir búsquedas semánticas más precisas sobre grandes cantidades de jugadores.

## Sistema de caché

Reducir tiempos de respuesta almacenando consultas frecuentes.

## Base de datos vectorial

Aumentar escalabilidad para manejar miles de registros.

## Monitoreo avanzado

Integración futura con herramientas como Grafana o Kibana.

---

# 📚 Referencias

OpenAI. (2025). OpenAI Documentation.

https://platform.openai.com/docs


LangChain. (2025). LangChain Documentation.

https://python.langchain.com/


Streamlit. (2025). Streamlit Documentation.

https://docs.streamlit.io/


Python Software Foundation. (2025). Python Documentation.

https://docs.python.org/