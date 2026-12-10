"""Hito M3 — Memory. Estadísticas de las partidas.

Completa las cinco funciones. Este módulo tiene el mismo formato que el examen práctico y
que el Control 2 (que usa datos muy parecidos a éstos, pero no idénticos): un CSV, dos
NamedTuple obligatorias y funciones que leen, filtran, agregan y ordenan esos datos.
NO cambies los nombres de las funciones, sus parámetros ni
los campos de las NamedTuple: el motor usa `lee_partidas` y `ranking` para pintar la
clasificación al terminar una partida.

Puedes añadir todas las funciones auxiliares que quieras. Escribe sus pruebas en
memory_stats_test.py y ejecuta ese módulo para probarlas.
"""

import csv
from datetime import datetime
from typing import NamedTuple, Optional

Tablero = NamedTuple("Tablero", [
    ("filas", int),
    ("columnas", int),
])

Partida = NamedTuple("Partida", [
    ("id_partida", str),
    ("jugador", str),
    ("fecha", datetime),
    ("tablero", Tablero),
    ("movimientos", int),
    ("parejas", int),
    ("segundos", int),
    ("dificultad", str),
])


def lee_partidas(ruta: str) -> list[Partida]:
    """Ejercicio 1."""
    partidas = []
    with open(ruta, "r", encoding="utf-8", newline="") as fichero:
        for fila in csv.DictReader(fichero):
            partidas.append(Partida(
                fila["id_partida"], fila["jugador"],
                datetime.strptime(fila["fecha"], "%Y-%m-%d %H:%M"),
                Tablero(int(fila["filas"]), int(fila["columnas"])),
                int(fila["movimientos"]), int(fila["parejas"]),
                int(fila["segundos"]), fila["dificultad"]))
    return partidas

def esta_terminada(partida: Partida) -> bool:
    return partida.parejas == partida.tablero.filas * partida.tablero.columnas // 2

def ranking(partidas: list, dificultad: Optional[str] = None, n: int = 3) -> list:
    """Ejercicio 2."""
    candidatas = [p for p in partidas if esta_terminada(p)
                  and (dificultad is None or p.dificultad == dificultad)]
    candidatas.sort(key=lambda p: (p.movimientos, p.segundos, p.fecha))
    return [(p.jugador, p.movimientos, p.segundos) for p in candidatas[:max(0, n)]]


def jugador_con_mas_victorias(partidas: list[Partida]) -> tuple:
    """Ejercicio 3."""
    victorias = {}
    for p in partidas:
        if esta_terminada(p):
            victorias[p.jugador] = victorias.get(p.jugador, 0) + 1
    if not victorias:
        return (None, 0)
    maximo = max(victorias.values())
    ganador = min(j for j, cantidad in victorias.items() if cantidad == maximo)
    return (ganador, maximo)


def mejor_tiempo_por_tablero(partidas: list[Partida]) -> dict:
    """Ejercicio 4."""
    mejores = {}
    for p in partidas:
        if esta_terminada(p):
            tablero = p.tablero
            if tablero not in mejores or (p.segundos, p.fecha) < (mejores[tablero].segundos, mejores[tablero].fecha):
                mejores[tablero] = p
    return {tablero: (p.jugador, p.segundos) for tablero, p in mejores.items()}


def partidas_por_mes(partidas: list[Partida], jugador: Optional[str] = None) -> dict:
    """Ejercicio 5."""
    conteo = {}
    for p in partidas:
        if jugador is None or p.jugador == jugador:
            mes = p.fecha.strftime("%Y-%m")
            conteo[mes] = conteo.get(mes, 0) + 1
    return dict(sorted(conteo.items()))
