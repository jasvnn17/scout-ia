import json

with open("data/jugadores.json", "r", encoding="utf-8") as file:
    jugadores = json.load(file)

def buscar_jugadores(posicion_buscada):

    resultados = []

    for jugador in jugadores:

        if jugador["posicion"].lower() == posicion_buscada.lower():

            resultados.append(jugador["nombre"])

    return resultados