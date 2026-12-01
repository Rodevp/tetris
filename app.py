import random

nombre = input("Escribe tu nombre: ")
puntos = 0
nivel = 1
lineas = 0

print(f"Bievenido, {nombre} | Puntos: {puntos} | Nivel: {nivel} | Lineas: {lineas}")

ANCHO = 10
ALTO = 20
PIEZAS = {
    "I": [[1,1,1,1]],
    "O": [[1,1],
            [1,1]],
    "T": [
        [0,1,0],
        [1,1,1]
               ],
    "Z": [
        [1,1,0],
        [0,1,1]
    ],
    "J": [
        [1,0,0],
        [1,1,1]
    ],
    "L": [
        [0,0,1],
        [1,1,1]
    ],
    "S": [
        [0,1,1],
        [1,1,0]
    ]
}


def crear_tablero() :

    tablero = []

    for _ in range(ALTO) :
        tablero.append([0] * ANCHO)

    return tablero


def dibujar_tablero(tablero) :

    for _, fila in enumerate(tablero) :
    
        linea = "|"
        
        for celda in fila:

            if celda == 2 :
                linea += "| "
            elif celda == 1 :
                linea +="# "
            else :
                linea += ". "

        linea += "|"

        print(linea)


def elegir_pieza() :
    nombre_pieza = random.choice(list(PIEZAS.keys()))
    return PIEZAS[nombre_pieza]


def dibujar_pieza(forma) :

    for fila in forma :
        linea = ""

        for celda in fila :
            if celda == 1 :
                linea += "# "
            else :
                linea += "  "

        print(linea)


def tablero_con_pieza(tablero, forma, fila, columna) :
    copia = []

    for tc in tablero :
        copia.append(tc[:]) #aprendido: hacemos copias de una lista con un slice [:] de forma completa.

    for f in range(len(forma)) :

        for c in range(len(forma[f])) :

            if forma[f][c] == 1 :
                copia[fila + f][columna + c] = 1


    return copia


tablero = crear_tablero()
pieza = elegir_pieza()
fila = 0
columna = 3

dibujar_tablero(tablero_con_pieza(tablero, pieza, fila, columna))