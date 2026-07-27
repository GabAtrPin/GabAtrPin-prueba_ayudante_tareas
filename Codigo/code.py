# Rellenar con el código solución
from sys import exit


def cambiar_datos(palabra: str) -> str:
    if not palabra.isdigit():
        match palabra:
            case "uno":
                return str(1)
            case "dos":
                return str(2)
            case "tres":
                return str(3)
            case "cuatro":
                return str(4)
            case "cinco":
                return str(5)
            case "seis":
                return str(6)
            case "siete":
                return str(7)
            case "ocho":
                return str(8)
            case "nueve":
                return str(9)
            case "cero":
                return str(0)
            case "Data corrupted":
                return "#"
            case _:
                print("error: no se pasó un dato útil")
                return str(palabra)
    elif palabra.isdigit():
        return str(palabra)


is_archivo: bool = None
entrada = input()
if ".txt" not in entrada:
    filas = entrada.split(";")
    is_archivo = False
else:
    try:
        with open(entrada, "r", encoding="utf-8") as archivo:
            filas = archivo.readlines()
        is_archivo = True
    except FileNotFoundError:
        print("error: el archivo no existe")
        exit()


n_columnas = 0
n_filas = len(filas)
for i, v in enumerate(filas):

    filas[i] = v.split(",")
    n_columnas = len(filas[i])
    for indice, variable in enumerate(filas[i]):
        filas[i][indice] = cambiar_datos(variable)

if is_archivo:
    print(entrada.rstrip(".txt"))
else:
    print(f"{n_columnas}x{n_filas}")
for _x in filas:
    output = "".join(_x)
    print(output)
