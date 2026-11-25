import os
from datetime import datetime


CARPETA_BATALLAS = "batallas"


def atributos(pokemon):
    return (f"Ataque: {pokemon.ataque} | Defensa: {pokemon.defensa} | "
            f"Vida: {pokemon.vida} | Nivel: {pokemon.nivel} | Evolucion: {pokemon.evolucion}")



class RegistroBatalla:

    def __init__(self, entrenador, mio, enemigo):
        self.fecha = datetime.now()
        self.lineas = []
        self.turno = 0

        self.lineas.append("=== COMBATE ===")
        self.lineas.append(f"Entrenador: {entrenador.nombre}")
        self.lineas.append(f"Pokémon: {mio.nombre}")
        self.lineas.append(f"Detalles: {atributos(mio)}")
        self.lineas.append(f"Enemigo: {enemigo.nombre}")
        self.lineas.append(f"Detalles Enemigo: {atributos(enemigo)}")

    def nuevo_turno(self):
        self.turno += 1
        self.lineas.append(f"== TURNO {self.turno} ==")

    def registrar_ataque(self, atacante, defensor, dano, especial, es_mio):
        if especial:
            self.lineas.append(f"{atacante.nombre} usa ataque especial ({atacante.ataque_especial})")
        else:
            self.lineas.append(f"{atacante.nombre} usa ataque normal")

        if es_mio:
            self.lineas.append(f"Daño de ataque: {dano}")
        else:
            self.lineas.append(f"{defensor.nombre} recibe ataque de {dano}")

        self.registrar_stats(defensor)

    def registrar_stats(self, pokemon):
        self.lineas.append(f"Stats de {pokemon.nombre} -> Defensa: {pokemon.defensa} | Vida: {pokemon.vida}")

    def registrar(self, texto):
        self.lineas.append(texto)

    def nombre_archivo(self):
        base = f"batalla_{self.fecha.strftime('%d-%m-%y_%H-%M')}"
        ruta = os.path.join(CARPETA_BATALLAS, base + ".txt")

        numero = 2
        while os.path.exists(ruta):
            ruta = os.path.join(CARPETA_BATALLAS, f"{base}_{numero}.txt")
            numero += 1

        return ruta

    def guardar(self, resultado):
        self.lineas.append(f"Resultado: {resultado}")
        self.lineas.append(f"Fecha y hora de la batalla: {self.fecha.strftime('%d-%m-%Y %H:%M')}")
        self.lineas.append("--------------------------")

        try:
            os.makedirs(CARPETA_BATALLAS, exist_ok=True)
            ruta = self.nombre_archivo()

            with open(ruta, "w", encoding="utf-8") as archivo:
                archivo.write("\n".join(self.lineas) + "\n")

        except IOError as error:
            print(f"\n[Error] No se pudo guardar el registro de la batalla: {error}")
            print("El combate cuenta igual, solo no quedo guardado en archivo.")
            return None

        print(f"\nRegistro de la batalla guardado en: {ruta}")
        return ruta



def listar_batallas():
    try:
        archivos = os.listdir(CARPETA_BATALLAS)

    except FileNotFoundError:
        return []

    except IOError as error:
        print(f"\n[Error] No se pudo revisar la carpeta '{CARPETA_BATALLAS}': {error}")
        return []

    batallas = []
    for nombre in archivos:
        if nombre.startswith("batalla_") and nombre.endswith(".txt"):
            batallas.append(nombre)

    batallas.sort(key=lambda nombre: os.path.getmtime(os.path.join(CARPETA_BATALLAS, nombre)))
    return batallas


def leer_batalla(nombre_archivo):
    ruta = os.path.join(CARPETA_BATALLAS, nombre_archivo)

    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            contenido = archivo.read()

    except FileNotFoundError:
        print(f"\n[Error] No se encontro el archivo '{nombre_archivo}'.")
        print("Revisa que el nombre este bien escrito (ejemplo: batalla_27-10-25_16-45.txt).")
        return False

    except UnicodeDecodeError:
        print(f"\n[Error] El archivo '{nombre_archivo}' esta danado y no se puede leer como texto.")
        return False

    except IOError as error:
        print(f"\n[Error] Ocurrio un problema al leer '{nombre_archivo}': {error}")
        return False

    print()
    print(contenido)
    return True


def menu_registro_batallas():
    while True:
        batallas = listar_batallas()

        print("\n===== REGISTRO DE BATALLAS =====")
        if batallas:
            for numero, nombre in enumerate(batallas, 1):
                print(f"{numero}. {nombre}")
        else:
            print("Aun no hay batallas registradas. Pelea un combate para crear una.")

        print("0. Regresar al menu principal")
        opcion = input("Elige el numero de la batalla o escribe el nombre del archivo: ")

        if opcion == "0":
            return

        if opcion == "":
            print("Opcion invalida.")
            continue

        if not opcion.isdigit():
            if not opcion.endswith(".txt"):
                opcion += ".txt"
            leer_batalla(opcion)
            continue

        try:
            indice = int(opcion) - 1
            if indice < 0:
                raise IndexError("indice negativo")
            nombre = batallas[indice]
        except IndexError:
            print(f"No existe la batalla numero {opcion}.")
            continue

        leer_batalla(nombre)
