#esta clase es unicamente para darle un control al menu y reutilizar codigo
def validar(valor_min: int, valor_max: int) -> int:
    ejecutando = True
    while ejecutando:
        try:
            op = int(input("Su opción --> "))
            if valor_min <= op <= valor_max:
                return op
            print(f"Error. Ingrese un numero entre {valor_min} y {valor_max}.")
        except ValueError:
            print("Error. Ingrese un numero valido.")


def menu(total_filas: int | None = None) -> None:
    print("\nPor favor elija una opcion:\n")
    if total_filas is not None:
        print(f"(Dataset: {total_filas} filas)")

    print("1) Mostrar metricas")
    print("2) Grafico: películas por año (barras)")
    print("3) Grafico: histograma de popularidad")
    print("4) Grafico: scatter Popularidad vs Votos")
    print("5) Numpy: normalizar popularidad y mostrar 5 filas")
    print("6) Web scraping: traer tabla HTML y mostrar preview")
    print("7) Modelo supervisado: regresion Popularidad~Votos + conclusion")
    print("8) Salir")

