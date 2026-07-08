import json
from pathlib import Path


# =========================================
# CONFIGURACIÓN DE LOGS
# =========================================

RUTA_LOGS = Path(__file__).resolve().parent.parent / "logs" / "logs.jsonl"


# =========================================
# CARGAR LOGS
# =========================================

def cargar_logs():

    registros = []

    with open(RUTA_LOGS, "r", encoding="utf-8") as archivo:

        for linea in archivo:

            registros.append(json.loads(linea))

    return registros


# =========================================
# 📊 MÉTRICA DE CONSISTENCIA
# =========================================

def calcular_consistencia():

    ejecuciones = cargar_logs()

    if len(ejecuciones) == 0:
        return 0

    respuestas_exitosas = 0

    for ejecucion in ejecuciones:

        if (
            ejecucion["respuesta_generada"] == True
            and ejecucion["errores"] == 0
        ):
            respuestas_exitosas += 1

    consistencia = (
        respuestas_exitosas / len(ejecuciones)
    ) * 100

    return round(consistencia, 2)


# =========================================
# 📊 ANÁLISIS DE LOGS
# =========================================

def analizar_logs():

    logs = cargar_logs()

    if len(logs) == 0:
        print("No existen registros.")
        return

    total = len(logs)

    latencias = [log["latencia_segundos"] for log in logs]

    memorias = [log["memoria_mb"] for log in logs]

    errores = sum(log["errores"] for log in logs)

    promedio_latencia = round(sum(latencias) / total, 2)

    promedio_memoria = round(sum(memorias) / total, 2)

    latencia_max = max(latencias)

    latencia_min = min(latencias)

    promedio_jugadores = round(
        sum(log["jugadores_recuperados"] for log in logs) / total,
        2
    )

    consistencia = calcular_consistencia()

    print("\n==============================================")
    print("     DASHBOARD DE MÉTRICAS DEL AGENTE")
    print("==============================================\n")

    print(f"📌 Total de ejecuciones: {total}")

    print(f"⏱️ Latencia promedio: {promedio_latencia} segundos")

    print(f"🚀 Latencia máxima: {latencia_max} segundos")

    print(f"⚡ Latencia mínima: {latencia_min} segundos")

    print(f"💾 Memoria promedio: {promedio_memoria} MB")

    print(f"⚽ Jugadores recuperados (promedio): {promedio_jugadores}")

    print(f"❌ Errores detectados: {errores}")

    print(f"✅ Consistencia del agente: {consistencia}%")

    print("\n==============================================")


# =========================================
# 🔍 DETECCIÓN DE PATRONES Y ANOMALÍAS
# =========================================

def detectar_anomalias():

    logs = cargar_logs()

    if len(logs) == 0:
        return

    latencia_promedio = sum(
        log["latencia_segundos"] for log in logs
    ) / len(logs)

    memoria_promedio = sum(
        log["memoria_mb"] for log in logs
    ) / len(logs)

    errores = sum(
        log["errores"] for log in logs
    )

    consistencia = calcular_consistencia()

    print("\n==============================================")
    print("      ANÁLISIS DE PATRONES")
    print("==============================================\n")

    if latencia_promedio > 8:
        print("⚠️ Latencia elevada. Se recomienda optimizar las consultas al modelo.")
    else:
        print("✅ Latencia dentro de un rango aceptable.")

    if memoria_promedio > 300:
        print("⚠️ Alto consumo de memoria detectado.")
    else:
        print("✅ Uso de memoria estable.")

    if errores > 0:
        print(f"⚠️ Se detectaron {errores} errores durante las ejecuciones.")
    else:
        print("✅ No se detectaron errores en las ejecuciones.")

    if consistencia < 90:
        print("⚠️ La consistencia del agente puede mejorar.")
    else:
        print("✅ El agente presenta una alta consistencia en las respuestas.")

    print("\n==============================================")


# =========================================
# EJECUCIÓN
# =========================================

if __name__ == "__main__":

    analizar_logs()

    detectar_anomalias()