import random
import msvcrt
import os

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

def limpiar_pantalla() :
    os.system("cls")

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


def mover_pieza(fila, columna, tecla) :
    if tecla == "a" :
        columna -= 1
    elif tecla == "d" :
        columna += 1
    elif tecla == "s" :
        fila += 1

    return fila, columna


def rotar(forma) :
    nueva = []

    for j in range(len(forma[0])) :
        nueva_fila = []
        for i in range(len(forma) - 1, -1, -1) : # rotar una matriz, formula. 
            nueva_fila.append(forma[i][j])

        nueva.append(nueva_fila)

    return nueva


def es_valida(tablero, forma, fila, columna) :

    for i in range(len(forma)) :

        for j in range(len(forma[i])) :

            if forma[i][j] == 1 :

                f = fila + i
                c = columna + j

                if c < 0 or c >= ANCHO :
                    return False

                if f >= ALTO :
                    return False

                if tablero[f][c] == 1 :
                    return False

    return True


def fijar_pieza(tablero, forma, fila, columna) :

    for i in range(len(forma)) :
        for j in range(len(forma[i])) :
            if forma[i][j] == 1 :
                tablero[fila + i][columna + j] = 1



tablero = crear_tablero()
pieza = elegir_pieza()
fila = 0
columna = 4
tecla = ""

while True :

    limpiar_pantalla()
    dibujar_tablero(tablero_con_pieza(tablero, pieza, fila, columna))
    print("Mueva la pieza: a, s, d. Rote la pieza con w o si desea salir q: ")
    tecla = msvcrt.getch().decode("utf-8", errors="ignore").lower()

    if msvcrt.kbhit() :
        tecla = msvcrt.getch().decode("utf-8", errors="ignore").lower()

    if tecla == "q" :
        print("Gracias por jugar")
        break

    elif tecla in ("a", "s", "d") :
        nueva_fila, nueva_columna = mover_pieza(fila, columna, tecla)

        if es_valida(tablero, pieza, nueva_fila, nueva_columna) :
            fila, columna = nueva_fila, nueva_columna
        elif tecla == "s" :
            fijar_pieza(tablero, pieza, fila, columna)
            pieza = elegir_pieza()
            fila = 0
            columna = 4

    elif tecla == "w" :
        rotada = rotar(pieza)

        if es_valida(tablero, rotada, fila, columna) :
            pieza = rotada

    else :
        print("tecla no valida")


