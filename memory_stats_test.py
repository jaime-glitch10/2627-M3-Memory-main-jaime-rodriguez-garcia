from memory_stats import *

# Escribe aquí una función de prueba por ejercicio (test_lee_partidas, ...) y llámalas desde
# el bloque de abajo con los parámetros de los «Resultados esperados» del README.

def test_lee_partidas(partidas):
    print("TEST lee_partidas")
    print("Número de partidas leídas:", len(partidas))
    print("Las dos primeras partidas son:")
    print(*partidas[:2], sep="\\n")
    print("Las dos últimas partidas son:")
    print(*partidas[-2:], sep="\\n")


def test_ranking(partidas, dificultad=None, n=3):
    print(f"TEST ranking\\nLas {n} mejores partidas de dificultad {dificultad} son:")
    for jugador, movimientos, segundos in ranking(partidas, dificultad, n):
        print(f"{jugador} con {movimientos} movimientos en {segundos} segundos.")


def test_jugador_con_mas_victorias(partidas):
    jugador, victorias = jugador_con_mas_victorias(partidas)
    print(f"TEST jugador_con_mas_victorias\\nEl jugador con más victorias es {jugador} con {victorias} partidas terminadas.")


def test_mejor_tiempo_por_tablero(partidas):
    print("TEST mejor_tiempo_por_tablero")
    for tablero, (jugador, segundos) in sorted(mejor_tiempo_por_tablero(partidas).items()):
        print(f"En el tablero {tablero.filas}x{tablero.columnas} el mejor tiempo es de {jugador} con {segundos} segundos.")


def test_partidas_por_mes(partidas, jugador=None):
    print(f"TEST partidas_por_mes\\nLas partidas por mes del jugador {jugador} son:")
    for mes, cantidad in partidas_por_mes(partidas, jugador).items():
        print(f"{mes}: {cantidad}")


if __name__ == "__main__":
    partidas = lee_partidas("./data/partidas.csv")
    test_lee_partidas(partidas)
    test_ranking(partidas)
    test_ranking(partidas, "DIFICIL")
    test_ranking(partidas, "FACIL", 5)
    test_jugador_con_mas_victorias(partidas)
    test_mejor_tiempo_por_tablero(partidas)
    test_partidas_por_mes(partidas)
    test_partidas_por_mes(partidas, "Bruno Salas")
    test_partidas_por_mes(partidas, "Nadie")
