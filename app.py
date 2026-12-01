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
tablero = []

nombre_pieza = random.choice(list(PIEZAS.keys()))
forma = PIEZAS[nombre_pieza]


for fila in forma :
    linea = ""

    for celda in fila :
        if celda == 1 :
            linea += "# "
        else :
            linea += "  "

    print(linea)


for fila in range(ALTO) :
    tablero.append([0] * ANCHO)

tablero[19][1] = 1
tablero[19][2] = 1


for index, fila in enumerate(tablero) :
    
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