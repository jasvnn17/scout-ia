import json
from pathlib import Path
from datetime import datetime


# =========================================
# CONFIGURACIÓN DE LOGS
# =========================================

RUTA_LOGS = Path(__file__).resolve().parent.parent / "logs" / "logs.jsonl"


def guardar_log(
    consulta,
    opcion,
    prioridad,
    jugadores_recuperados,
    latencia,
    memoria_mb,
    modelo,
    respuesta_generada=True,
    errores=0
):
    """
    Guarda un registro de ejecución del agente.
    """

    log = {
        "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "consulta": consulta,
        "opcion": opcion,
        "prioridad": prioridad,
        "jugadores_recuperados": jugadores_recuperados,
        "latencia_segundos": latencia,
        "memoria_mb": memoria_mb,
        "modelo": modelo,
        "respuesta_generada": respuesta_generada,
        "errores": errores
    }

    with open(RUTA_LOGS, "a", encoding="utf-8") as archivo:
        archivo.write(json.dumps(log, ensure_ascii=False) + "\n")