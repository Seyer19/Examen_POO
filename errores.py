def prueba_value_error():
    try:
        int("Pikachu")
    except ValueError as error:
        print(f"Ocurrio un ValueError: {error}")
        print("Se manejo con except ValueError: no se puede convertir texto a numero.")


def prueba_index_error():
    equipo = ["Squirtle", "Charmander", "Pichu"]
    try:
        print(equipo[10])
    except IndexError as error:
        print(f"Ocurrio un IndexError: {error}")
        print("Se manejo con except IndexError: la lista solo tiene 3 Pokemon.")


def prueba_zero_division_error():
    try:
        print(100 / 0)
    except ZeroDivisionError as error:
        print(f"Ocurrio un ZeroDivisionError: {error}")
        print("Se manejo con except ZeroDivisionError: no se puede dividir entre cero.")


def prueba_file_not_found_error():
    try:
        with open("archivo_que_no_existe.txt", "r") as archivo:
            print(archivo.read())
    except FileNotFoundError as error:
        print(f"Ocurrio un FileNotFoundError: {error}")
        print("Se manejo con except FileNotFoundError: el archivo no existe.")


def prueba_io_error():
    try:
        with open(".", "w") as archivo:
            archivo.write("Hola")
    except IOError as error:
        print(f"Ocurrio un IOError: {error}")
        print("Se manejo con except IOError: no se puede escribir en una carpeta.")


def menu_pruebas_errores():
    while True:
        print("\n===== PRUEBAS DE MANEJO DE ERRORES =====")
        print("1. ValueError")
        print("2. IndexError")
        print("3. ZeroDivisionError")
        print("4. FileNotFoundError")
        print("5. IOError")
        print("0. Regresar")
        opcion = input("Elige una prueba: ")

        if opcion == "1":
            prueba_value_error()
        elif opcion == "2":
            prueba_index_error()
        elif opcion == "3":
            prueba_zero_division_error()
        elif opcion == "4":
            prueba_file_not_found_error()
        elif opcion == "5":
            prueba_io_error()
        elif opcion == "0":
            return
        else:
            print("Opcion invalida. Escribe un numero del 0 al 5.")
