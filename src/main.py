import json
import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI
from memory import memory

# =========================================
# 🔵 CONFIGURACIÓN
# =========================================

env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

token = os.getenv("GITHUB_TOKEN")

if not token:
    raise ValueError("❌ No se encontró el GITHUB_TOKEN")

client = OpenAI(
    api_key=token,
    base_url="https://models.inference.ai.azure.com"
)

# =========================================
# 🔵 CARGAR DATOS
# =========================================

ruta = Path(__file__).resolve().parent.parent / "data" / "jugadores.json"

with open(ruta, "r", encoding="utf-8") as file:
    jugadores = json.load(file)

print("\n📋 Lista de jugadores:\n")

for jugador in jugadores:
    print(f"{jugador['nombre']} - {jugador['posicion']} - {jugador['goles']} goles")

# =========================================
# 🔵 FUNCIÓN RAG (RETRIEVAL)
# =========================================

def buscar_jugadores(jugadores, posicion=None, edad_max=None, rendimiento=None):
    resultados = []

    for j in jugadores:
        if posicion and j["posicion"].lower() != posicion.lower():
            continue
        if edad_max and j["edad"] > edad_max:
            continue
        if rendimiento and j["rendimiento"].lower() != rendimiento.lower():
            continue

        resultados.append(j)

    return resultados[:5]  # top 5

# =========================================
# 🔵 PARTE 1: ANÁLISIS INDIVIDUAL
# =========================================

jugador = jugadores[0]

prompt_analisis = f"""
Eres un scout profesional de fútbol.

Analiza este jugador:

Nombre: {jugador['nombre']}
Edad: {jugador['edad']}
Posición: {jugador['posicion']}
Goles: {jugador['goles']}
Asistencias: {jugador['asistencias']}
Rendimiento: {jugador['rendimiento']}

Entrega:
- Análisis
- Fortalezas
- Debilidades
- Recomendación final
"""

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": prompt_analisis}]
)

print("\n🔍 ANÁLISIS IA:\n")
print(response.choices[0].message.content)

# =========================================
# 🔵 PARTE 2: RAG REAL (MEJORADO 🔥)
# =========================================

print("\n🤖 RECOMENDACIÓN CON RAG:\n")

# 🔥 Consulta del usuario
consulta = "Recomiéndame delanteros jóvenes con alto rendimiento"

# 🔥 Retrieval
resultados = buscar_jugadores(
    jugadores,
    posicion="Delantero",
    edad_max=23,
    rendimiento="Alto"
)

# 🔥 Mostrar resultados
print("📊 Jugadores encontrados:\n")
for j in resultados:
    print(f"{j['nombre']} ({j['edad']} años) - {j['goles']} goles")

# 🔥 Crear contexto
contexto = ""

for j in resultados:
    contexto += f"""
Nombre: {j['nombre']}
Edad: {j['edad']}
Posición: {j['posicion']}
Goles: {j['goles']}
Asistencias: {j['asistencias']}
Rendimiento: {j['rendimiento']}
Descripción: {j['descripcion']}
---
"""

# =========================================
# 🔥 PROMPTS PRO
# =========================================

prompt_scouting = f"""
Eres un scout profesional de fútbol chileno.

Analiza los siguientes jugadores:

{contexto}

Entrega:
- Top 3 jugadores recomendados
- Justificación
- Proyección futura
"""

prompt_sub20 = f"""
Eres un scout especializado en fútbol joven.

Usa SOLO esta información:

{contexto}

Recomienda jugadores menores de 20 años con alto potencial.

Entrega:
- Jugadores
- Fortalezas
- Proyección
"""

prompt_low_profile = f"""
Eres un scout profesional.

Tu objetivo es encontrar talento oculto.

Usa SOLO esta información:

{contexto}

Recomienda jugadores poco conocidos con alto potencial.

Entrega:
- Jugadores recomendados
- Por qué son fichajes inteligentes
- Riesgos
"""

prompt_fichaje = f"""
Eres director deportivo de un club chileno.

Usa esta información:

{contexto}

¿Qué jugadores ficharías?

Entrega:
- Jugadores
- Justificación
- Nivel de riesgo
"""

# =========================================
# 🔥 SELECTOR DE PROMPT (PRO 🔥)
# =========================================

print("""
Selecciona tipo de análisis:
1. Scouting general de jugadores
2. Talento Sub-20
3. Talento oculto de jugadores
4. Fichajes Recomendados
""")

opcion = input("Opción: ")

# =========================================
# 🔥 PLANIFICACIÓN DEL AGENTE
# =========================================

print("\n🧠 Planificando análisis...\n")

if opcion == "1":
    print("✅ Estrategia seleccionada: Scouting general")
    prioridad = "Análisis completo de rendimiento"

elif opcion == "2":
    print("✅ Estrategia seleccionada: Talento joven")
    prioridad = "Detectar proyección futura"

elif opcion == "3":
    print("✅ Estrategia seleccionada: Talento oculto")
    prioridad = "Buscar jugadores poco conocidos"

elif opcion == "4":
    print("✅ Estrategia seleccionada: Fichajes")
    prioridad = "Evaluar riesgo y rendimiento"

else:
    print("⚠️ Estrategia por defecto")
    prioridad = "Análisis estándar"

print(f"🎯 Prioridad actual: {prioridad}\n")

if opcion == "1":
    prompt_final = prompt_scouting
elif opcion == "2":
    prompt_final = prompt_sub20
elif opcion == "3":
    prompt_final = prompt_low_profile
elif opcion == "4":
    prompt_final = prompt_fichaje
else:
    print("⚠️ Opción inválida, usando scouting general")
    prompt_final = prompt_scouting

# =========================================
# 🔥 MEMORIA DEL AGENTE
# =========================================

chat_history = memory.load_memory_variables({})

historial = ""

for mensaje in chat_history.get("chat_history", []):
    historial += str(mensaje.content) + "\n"

# =========================================
# 🔥 LLAMADA IA (CONTROLADA / SERIA)
# =========================================

response_rag = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {
            "role": "system",
            "content": "Eres un scout profesional de fútbol. Responde de forma seria, objetiva y basada solo en los datos entregados. No inventes información."
        },
        {
            "role": "user",
            "content": f"""
Historial de conversación:
{historial}

Nueva consulta:
{prompt_final}
"""
        }
    ],
    temperature=0.2,
    top_p=0.9,
    max_tokens=600
)

print("\n🧠 RESPUESTA IA (RAG):\n")
print(response_rag.choices[0].message.content)

# =========================================
# 🔥 GUARDAR MEMORIA
# =========================================

memory.save_context(
    {"input": prompt_final},
    {"output": response_rag.choices[0].message.content}
)


