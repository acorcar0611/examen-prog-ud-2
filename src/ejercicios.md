# Ejercicios – 1.º DAW B

## Ejercicio 1

### a)

Si `disponibles = 0`, entraría en el primer `if`, luego en el segundo y en el tercero. Saldría:

`Quedan pocas entradas`.

### b)

Se cambiaría el segundo y tercer `if` por `elif`:

```python
if disponibles == 0:
    print("Aforo completo")
elif disponibles < 5:
    print("Últimas entradas disponibles")
elif disponibles < 15:
    print("Quedan pocas entradas")
else:
    print("Disponibilidad normal")
```

## Ejercicio 2

### a)

Se mostraría:

- `"A001"`
- `"B002"`
- `"C003"`

### b)

`Continue` sirve para que continúe, siga fuera del búcle que tenga el código, en este caso print Break sirve para salirse del búcle , por lo que no llega al `print`.

### c)

Solo se mostraría `"A001"`.

## Ejercicio 3

### a)

Primero, el programa accede al `try` y, como a código, se le asigna `None`, entra al bucle `while`, en el que le pide el código de descuento al usuario.

Al introducir `"CINE10"` e intentar convertirlo a `int`, lanzaría la excepción de `ValueError` mostrando el mensaje.

### b)

Hay un error, ya que el objetivo de la función es pedir un código de descuento hasta que introduzca uno válido y ahora no está bien hecho.

```python
def pedir_codigo_descuento() -> int:
    codigo: int | None = None

    while codigo is None:
        try:
            codigo = int(input("Código de descuento: "))
        except ValueError:
            print("Error: el código debe ser un número entero.")
        else:
            return codigo
```

## Ejercicio 4

```python
def pedir_cantidad() -> int:
    cantidad: int | None = None

    while cantidad is None:
        try:
            cantidad = int(input("Introduce la cantidad de entradas: "))

            while cantidad <= 0:
                print("Error: la cantidad debe ser mayor a 0.")
                cantidad = int(input("Introduce la cantidad de entradas: "))

        except ValueError:
            print("Error: debes introducir un número entero.")
        else:
            return cantidad
```

## Ejercicio 5

```python
def confirmar_reserva() -> bool:
    respuesta: str = input(
        "¿Confirmas la reserva? (s/n): "
    ).strip().lower()

    for i in range(3):
        if respuesta == "s" or respuesta == "n":
            break

        if respuesta != "s" or respuesta != "n":
            print("Error: debes introducir s o n.")
            respuesta = input(
                "¿Confirmamos la reserva? (s/n): "
            ).strip().lower()

    validez: bool = ""

    if respuesta == "s":
        validez = True
    else:
        validez = False

    return validez
```

## Ejercicio 6

Se utilizaría el nivel `WARNING`, ya que quieres darle atención a que quedan menos de 5 entradas.

Se colocaría justo después de `disponibles`:

```python
logging.warning("Cantidad disponible: ", disponibles)
logging.warning("Cantidad a reservar: ", cantidad)
```

## Ejercicio 7

### a)

`Step Over` para seguir ejecutando más pasos.

### b)

Solo se cambiaría la instrucción de recaudación.

Se sustituye por:

```python
recaudacion -= importe
```

Fallaba porque había un `+`.

### c)

Recaudación debería de valer `60.0`.

## Ejercicio 8

### a)

```python
assert disponibles < 0, "El número de entradas disponibles no puede ser negativo."
```

### b)

Se lanzaría una excepción del `assert` con el mensaje incluido.

Usamos `assert` para comprobar que nuestro programa funciona sin necesidad de depurar, solo comprueba si se hace lo que queremos que haga, si una condición se cumple como queremos.

### c)

No. El `assert` solo verifica si una condición se cumple como debería. Para detectar si un usuario introduce una cantidad <= 0, lo metería dentro de un `if` y haría un `raise`.

## Ejercicio 9

### a)

La documentación técnica de un programa va dirigida a los programadores, el usuario no accede a esa información.

Se usa para establecer información sobre el programa, qué hace, qué parámetros usa y qué son, qué devuelve una función, qué raise pueden dar... Información para entender el programa.

### b)

Para añadir una tarea pendiente en el mismo código se añadiría un comentario, que se hace mediante `#` y solo es para añadir anotaciones, no tienen ningún valor en el código.

```python
def ejemplo() -> None:
    # Añadir docstring el próximo día.
```

## Ejercicio 10

```python
def filtrar_referencias(cadena: str) -> str:
    """
    Recibe una lista de cadenas de caracteres con las referencias
    de las entradas vendidas y clasifica según unas condiciones.

    Args:
        cadena: lista de caracteres con las referencias.

    Returns:
        Devuelve una cadena con las referencias clasificadas.

    Raises:
        ValueError: Si se encuentra una referencia vacía.
    """

    cadena = cadena.split(",")

    longitud: int = len(cadena)
    contador: int = 1

    for referencia in cadena:
        if referencia == "":
            raise ValueError(
                "Error: Se han encontrado referencias de reservas vacías"
            )

        resultado = ""

        if (referencia[1].isdigit()) or (referencia[1] > "M"):
            pass
        else:
            resultado = resultado + contador + "." + referencia + "\n"
            contador += 1

    return resultado


En el main se controlaría el raise con un try-except:

except ValueError as error:
    print(e)
```