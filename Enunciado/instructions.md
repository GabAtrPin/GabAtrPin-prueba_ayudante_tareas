## Introducción
Esta es una pregunta enfocada en manejo de strings y archivos; la nasa se ha dado cuneta que los estudiantes de pregrado son mano de obra muy barat y facíl de sobreecplotar, por lo que se le ocurrió recurrir a este recurso abudante del DCC cuando se les cayó DS9.
## Objetivo
Siempre se espera que el código entregado no tenga errors que impidan su funcionaimento; es decir, que no se caíga en ningun momento.

### Parte 1
Se dará data en una matriz mediante un archivo (se pasa el nombre del archivo que siempre termina en .txt) o una string separada por coma (,) y punto y coma (;) para demarcar columnas y filas. Esta data se debe mostrar en la consola usando prints, junto a el nombre del archivo (si tiene) o el tamaño de la matriz (si no tiene)

### Parte 2
Se pide que se altére celdas dadas, de acorde con las siguientes reglas:
1) si la celda dice "Data corrupted" se debe cambiar por un "#" 
2) si la data es un numero del 0-9 se debe cambiar por el número; "uno" -> 1

## Ejemplo
#### Input
```py code.py
cero,cero,cero;uno,1,1;Data corrupted,Data corrupted,dos
```

#### Output
```
3x3
000
111
##2

```
**Explicación:** 
primero sale el tamaño de la matriz (3x3)
y despues la matriz, con los numero cambiado por numeros, y el "Data corrupted" por un gato