import json
import os
import psutil
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI
from memory import memory
from logger import guardar_log
import time
from datetime import datetime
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
# 🔵 CONFIGURACIÓN DE LOGS
# =========================================

ruta_logs = Path(__file__).resolve().parent.parent / "logs" / "logs.jsonl"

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

# =========================================
# 🔥 PROCESO RAG
# =========================================

print("\n🔍 Ejecutando proceso RAG...\n")

print("✔ Paso 1: Recuperando jugadores desde la base de datos")
print("✔ Paso 2: Aplicando filtros")
print(f"✔ Paso 3: Se encontraron {len(resultados)} jugadores")

print("\n📌 Criterios utilizados:")
print("   • Posición: Delantero")
print("   • Edad máxima: 23 años")
print("   • Rendimiento: Alto\n")

# 🔥 Mostrar resultados
print("📊 Jugadores encontrados:\n")
for j in resultados:
    print(f"{j['nombre']} ({j['edad']} años) - {j['goles']} goles")

# 🔥 Crear contexto

print("\n📄 Construyendo contexto para el modelo...\n")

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

print("✅ Contexto generado correctamente.\n")

# =========================================
# 🔥 PROMPTS PRO
# =========================================

prompt_scouting = f"""
# Rol

Eres un scout profesional de fútbol chileno contratado por un club de primera división.

# Objetivo

Analizar los jugadores recuperados desde la base de datos y recomendar los tres mejores según su rendimiento.

# Información disponible

{contexto}

# Reglas

- Utiliza únicamente la información entregada.
- No inventes estadísticas.
- Justifica cada decisión utilizando los datos.
- Considera edad, goles, asistencias, rendimiento y descripción.
- Prioriza el rendimiento deportivo antes que la edad.

# Formato

Para cada jugador entrega:

• Nombre

• Motivos de la recomendación

• Fortalezas

• Debilidades

• Proyección

Al finalizar indica cuál sería el mejor fichaje.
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
# Rol

Eres un scout especializado en descubrir talento oculto.

# Objetivo

Encontrar jugadores con gran potencial que todavía no sean figuras consolidadas.

# Contexto

{contexto}

# Reglas

- Usa únicamente los datos disponibles.
- Justifica todas las recomendaciones.
- Analiza el potencial de crecimiento.
- Considera rendimiento, edad y descripción.

# Formato

Para cada jugador entrega:

• Nombre

• Motivos por los que es un talento oculto

• Riesgos del fichaje

• Potencial de desarrollo

Finaliza indicando cuál sería la apuesta más rentable.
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

# =========================================
# 🔒 VALIDACIÓN DE ENTRADA
# =========================================

while True:

    opcion = input("Opción: ").strip()

    if opcion in ["1", "2", "3", "4"]:
        break

    print("\n❌ Opción inválida.")
    print("Ingrese únicamente 1, 2, 3 o 4.\n")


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

print(f"🎯 Prioridad actual: {prioridad}\n")


if opcion == "1":
    prompt_final = prompt_scouting

elif opcion == "2":
    prompt_final = prompt_sub20

elif opcion == "3":
    prompt_final = prompt_low_profile

elif opcion == "4":
    prompt_final = prompt_fichaje
# =========================================
# 🔥 MEMORIA DEL AGENTE
# =========================================
chat_history = memory.load_memory_variables({})

cantidad = len(chat_history.get("chat_history", []))

print(f"🧠 Memoria recuperada: {cantidad} conversaciones.\n")

historial = ""

for mensaje in chat_history.get("chat_history", []):
    historial += str(mensaje.content) + "\n"

# =========================================
# 🔥 LLAMADA IA (CONTROLADA / SERIA)
# =========================================

# =========================================
# 🔒 USO RESPONSABLE DEL AGENTE
# =========================================

print("\n🔒 Uso responsable del agente")
print("• El análisis utiliza únicamente los datos disponibles en la base de jugadores.")
print("• No se procesan datos personales sensibles.")
print("• La API Key se gestiona mediante variables de entorno (.env).")
print("• Las recomendaciones generadas por IA son un apoyo para la toma de decisiones y no reemplazan el criterio de un scout profesional.\n")

# =========================================
# ⏱️ INICIO MEDICIÓN DE LATENCIA
# =========================================

inicio = time.time()

# =========================================
# ⚠️ CONTROL DE ERRORES
# =========================================

errores = 0
respuesta_generada = True

try:

    response_rag = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": (
                    "Eres un scout profesional de fútbol. "
                    "Responde de forma seria, objetiva y basada únicamente en los datos entregados. "
                    "No inventes información bajo ninguna circunstancia."
                )
            },
            {
                "role": "user",
                "content": f"""
📊 CONTEXTO RECUPERADO (RAG)
----------------------------
🧠 Historial de conversación:
{historial}

⚽ Consulta del usuario:
{prompt_final}

🎯 Instrucción:
Usa SOLO la información entregada arriba para analizar jugadores y responder.
"""
            }
        ],
        temperature=0.2,
        top_p=0.9,
        max_tokens=600
    )

except Exception as error:

    errores = 1
    respuesta_generada = False

    print("\n❌ Error durante la ejecución del modelo:")
    print(error)

    response_rag = None

# =========================================
# ⏱️ FIN MEDICIÓN DE LATENCIA
# =========================================

fin = time.time()
latencia = round(fin - inicio, 3)

# =========================================
# 💾 MEDICIÓN DE USO DE RECURSOS
# =========================================

proceso = psutil.Process(os.getpid())

memoria_usada = round(
    proceso.memory_info().rss / (1024 * 1024),
    2
)


print("\n🚀 Enviando contexto recuperado al modelo GPT-4o Mini...\n")

print("\n🧠 RESPUESTA IA (RAG):\n")

if respuesta_generada:

    print(response_rag.choices[0].message.content)

else:

    print("No fue posible generar una respuesta.")

print(f"\n⏱️ Latencia de respuesta: {latencia} segundos")
print(f"💾 Memoria utilizada: {memoria_usada} MB")


# =========================================
# 📝 GUARDAR LOG DE EJECUCIÓN
# =========================================

guardar_log(
    consulta=consulta,
    opcion=opcion,
    prioridad=prioridad,
    jugadores_recuperados=len(resultados),
    latencia=latencia,
    memoria_mb=memoria_usada,
    modelo="gpt-4o-mini",
    respuesta_generada=True,
    errores=0
)

print("📝 Log guardado correctamente.")


# =========================================
# 🔥 GUARDAR MEMORIA
# =========================================

memory.save_context(
    {"input": prompt_final},
    {"output": response_rag.choices[0].message.content}
)