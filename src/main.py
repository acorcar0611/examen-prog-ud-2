AFORO: int = 50

PRECIO_ENTRADA: float = 7.50



def mostrar_menu() -> None:

    print("\n--- RESERVAS DE CINE ---")

    print("1. Reservar entradas")

    print("2. Cancelar entradas")

    print("3. Consultar disponibilidad")

    print("4. Consultar recaudación")

    print("0. Salir")



def pedir_opcion() -> str:

    return input("Selecciona una opción: ").strip()



def pedir_cantidad() -> int:

    cantidad: int | None = None


    while cantidad is None:

        try:

            cantidad = int(input("Introduce la cantidad de entradas: "))

        except ValueError:

            print("Error: debes introducir un número entero.")


    return cantidad



def calcular_importe(cantidad: int) -> float:

    return cantidad * PRECIO_ENTRADA



def reservar_entradas(ocupadas: int, recaudacion: float) -> tuple[int, float]:

    cantidad: int = pedir_cantidad()


    if cantidad <= 0:

        raise ValueError("La cantidad debe ser positiva.")


    disponibles: int = AFORO - ocupadas


    if cantidad > disponibles:

        raise ValueError("No hay suficientes entradas disponibles.")


    importe: float = calcular_importe(cantidad)


    ocupadas += cantidad

    recaudacion += importe


    print(f"Reserva realizada: {cantidad} entradas.")

    print(f"Importe: {importe:.2f} €")


    return ocupadas, recaudacion



def cancelar_entradas(ocupadas: int, recaudacion: float) -> tuple[int, float]:

    cantidad: int = pedir_cantidad()


    if cantidad <= 0:

        raise ValueError("La cantidad debe ser positiva.")


    if cantidad > ocupadas:

        raise ValueError("No se pueden cancelar más entradas de las reservadas.")


    importe: float = calcular_importe(cantidad)


    ocupadas -= cantidad

    recaudacion -= importe


    print(f"Cancelación realizada: {cantidad} entradas.")

    print(f"Importe devuelto: {importe:.2f} €")


    return ocupadas, recaudacion



def consultar_disponibilidad(ocupadas: int) -> None:

    disponibles: int = AFORO - ocupadas


    print(f"\nAforo total: {AFORO}")

    print(f"Entradas reservadas: {ocupadas}")

    print(f"Entradas disponibles: {disponibles}")



def consultar_recaudacion(recaudacion: float) -> None:

    print(f"\nRecaudación actual: {recaudacion:.2f} €")



def procesar_opcion(opcion: str, ocupadas: int, recaudacion: float) -> tuple[int, float]:

    if opcion == "1":

        ocupadas, recaudacion = reservar_entradas(ocupadas, recaudacion)


    elif opcion == "2":

        ocupadas, recaudacion = cancelar_entradas(ocupadas, recaudacion)


    elif opcion == "3":

        consultar_disponibilidad(ocupadas)


    elif opcion == "4":

        consultar_recaudacion(recaudacion)


    return ocupadas, recaudacion



def main() -> None:

    ocupadas: int = 0

    recaudacion: float = 0.0

    opcion: str = ""


    while opcion != "0":

        mostrar_menu()

        opcion = pedir_opcion()


        if opcion in ("1", "2", "3", "4"):

            try:

                ocupadas, recaudacion = procesar_opcion(opcion, ocupadas, recaudacion)

            except ValueError as e:

                print(f"Error: {e}")


        elif opcion != "0":

            print("Opción incorrecta.")


    print("\nPrograma finalizado.")



if __name__ == "__main__":

    main