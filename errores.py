import sys


# ==========================================================
#  LECTURA SEGURA DE DATOS
#  Todas las lecturas del programa pasan por estas funciones,
#  asi cada input() queda protegido con try / except.
# ==========================================================

def leer_texto(mensaje, permitir_vacio=True):
    """Lee texto del usuario sin que el programa se detenga."""
    while True:
        try:
            texto = input(mensaje).strip()

        except KeyboardInterrupt:
            # El usuario presiono Ctrl+C
            print("\n[Aviso] Interrupcion detectada. Usa la opcion 'Salir' del menu para terminar.")
            texto = ""

        except EOFError:
            # Ya no hay entrada disponible (Ctrl+D o la entrada se cerro).
            # No se puede seguir leyendo, asi que se termina de forma controlada.
            print("\n[Aviso] Se cerro la entrada de datos. Terminando el programa.")
            sys.exit(0)

        if texto or permitir_vacio:
            return texto

        print("[Error] Este campo no puede quedar vacio.")


def leer_entero(mensaje, minimo=None, maximo=None):
    """Lee un numero entero y repite la pregunta hasta que sea valido."""
    while True:
        texto = leer_texto(mensaje)

        try:
            numero = int(texto)

        except ValueError:
            print(f"[Error] '{texto}' no es un numero entero valido. Intenta de nuevo.")
            continue

        if minimo is not None and numero < minimo:
            print(f"[Error] El numero debe ser mayor o igual a {minimo}.")
        elif maximo is not None and numero > maximo:
            print(f"[Error] El numero debe ser menor o igual a {maximo}.")
        else:
            return numero


def mostrar_error(error, como_se_manejo):
    """Muestra de forma entendible que error ocurrio y como se manejo."""
    print("\n  >>> Se genero una excepcion controlada <<<")
    print(f"  Tipo de error : {type(error).__name__}")
    print(f"  Mensaje       : {error}")
    print(f"  Como se manejo: {como_se_manejo}")


# ==========================================================
#  PRUEBAS DE MANEJO DE ERRORES
#  Cada prueba provoca un error a proposito y lo atrapa.
# ==========================================================

def prueba_value_error():
    print("\nOperacion: int('Pikachu')  -> convertir texto a numero")
    try:
        int("Pikachu")
    except ValueError as error:
        mostrar_error(error, "Se atrapo con 'except ValueError'. En el juego se vuelve a pedir el numero.")


def prueba_index_error():
    equipo = ["Squirtle", "Charmander", "Pichu"]
    print(f"\nOperacion: equipo[10]  -> la lista solo tiene {len(equipo)} elementos")
    try:
        print(equipo[10])
    except IndexError as error:
        mostrar_error(error, "Se atrapo con 'except IndexError'. Se evita acceder a una posicion inexistente.")


def prueba_zero_division_error():
    print("\nOperacion: promedio de ataque de 0 Pokemon atrapados -> 0 / 0")
    ataques = []
    try:
        promedio = sum(ataques) / len(ataques)
        print(f"Promedio: {promedio}")
    except ZeroDivisionError as error:
        mostrar_error(error, "Se atrapo con 'except ZeroDivisionError'. Se toma el promedio como 0.")


def prueba_file_not_found_error():
    archivo = "archivo_que_no_existe.txt"
    print(f"\nOperacion: abrir para lectura '{archivo}'")
    try:
        with open(archivo, "r") as f:
            print(f.read())
    except FileNotFoundError as error:
        mostrar_error(error, "Se atrapo con 'except FileNotFoundError'. Se avisa al usuario en vez de cerrar el programa.")


def prueba_io_error():
    # Una carpeta no se puede abrir como si fuera un archivo de texto.
    # Esto produce un error de entrada/salida (IOError es lo mismo que OSError en Python 3).
    ruta = "."
    print(f"\nOperacion: escribir en '{ruta}' (es una carpeta, no un archivo)")
    try:
        with open(ruta, "w") as f:
            f.write("Datos del Pokemon")
    except IOError as error:
        mostrar_error(error, "Se atrapo con 'except IOError'. No se pudo escribir, pero el programa sigue.")


def prueba_key_error():
    tipos = {"Agua": "Squirtle", "Fuego": "Charmander"}
    print("\nOperacion: tipos['Roca']  -> la llave no existe en el diccionario")
    try:
        print(tipos["Roca"])
    except KeyError as error:
        mostrar_error(error, "Se atrapo con 'except KeyError'. Se informa que el tipo no existe.")


def prueba_type_error():
    print("\nOperacion: 'Nivel ' + 5  -> sumar texto con numero")
    try:
        print("Nivel " + 5)
    except TypeError as error:
        mostrar_error(error, "Se atrapo con 'except TypeError'. Se debe convertir con str() antes de sumar.")


def prueba_attribute_error():
    print("\nOperacion: pokemon = None; pokemon.nombre")
    pokemon = None
    try:
        print(pokemon.nombre)
    except AttributeError as error:
        mostrar_error(error, "Se atrapo con 'except AttributeError'. Se verifica que exista el Pokemon antes de usarlo.")


def prueba_try_completo():
    print("\nOperacion: dividir 100 entre un numero que tu elijas (muestra try/except/else/finally)")
    divisor = leer_entero("Escribe el divisor (prueba con 0): ")
    try:
        resultado = 100 / divisor
    except ZeroDivisionError as error:
        mostrar_error(error, "Se atrapo con 'except ZeroDivisionError'.")
    else:
        print(f"  [else] No hubo error. 100 / {divisor} = {resultado}")
    finally:
        print("  [finally] Este bloque se ejecuta SIEMPRE, haya error o no.")


PRUEBAS = {
    "1": ("ValueError (dato numerico invalido)", prueba_value_error),
    "2": ("IndexError (posicion fuera de la lista)", prueba_index_error),
    "3": ("ZeroDivisionError (division entre cero)", prueba_zero_division_error),
    "4": ("FileNotFoundError (archivo inexistente)", prueba_file_not_found_error),
    "5": ("IOError (error de lectura/escritura)", prueba_io_error),
    "6": ("KeyError (llave inexistente en diccionario)", prueba_key_error),
    "7": ("TypeError (operacion con tipos incompatibles)", prueba_type_error),
    "8": ("AttributeError (atributo de un objeto None)", prueba_attribute_error),
    "9": ("try / except / else / finally (con tu numero)", prueba_try_completo),
}


def menu_pruebas_errores():
    while True:
        print("\n===== PRUEBAS DE MANEJO DE ERRORES =====")
        for numero, (descripcion, _) in PRUEBAS.items():
            print(f"{numero}. {descripcion}")
        print("0. Regresar al menu principal")

        opcion = leer_texto("Elige una prueba: ")

        if opcion == "0":
            return

        try:
            descripcion, prueba = PRUEBAS[opcion]
        except KeyError:
            print("Opcion invalida. Escribe un numero del 0 al 9.")
            continue

        prueba()
