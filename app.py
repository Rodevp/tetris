nombre = input("Escribe tu nombre: ")
puntos = 0
nivel = 1
lineas = 0

print(f"Bievenido, {nombre} | Puntos: {puntos} | Nivel: {nivel} | Lineas: {lineas}")

ANCHO = 10
ALTO = 20
tablero = []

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