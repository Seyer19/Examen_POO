import sqlite3
from datetime import datetime

from entrenador import Entrenador
from pokemones import TIPOS, crear_pokemon, elegir_pokemon_inicial
from errores import leer_texto, leer_entero

RUTA_BDD = "pokedex.db"


def verificar_archivo_bdd():
    """Revisa si el archivo de la base de datos existe y se puede leer."""
    try:
        with open(RUTA_BDD, "rb") as archivo:
            archivo.read(16)  # Lee los primeros bytes para comprobar el acceso
        return True

    except FileNotFoundError:
        print(f"\n[Aviso] No se encontro el archivo '{RUTA_BDD}'. Se creara uno nuevo.")
        return False

    except IOError as error:
        # Por ejemplo: sin permisos de lectura (PermissionError es un tipo de IOError)
        print(f"\n[Error] No se pudo leer '{RUTA_BDD}': {error}")
        return False


def crear_bdd():
    conexion = None
    try:
        conexion = sqlite3.connect(RUTA_BDD)
        cursor = conexion.cursor()

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS partidas (
                id_partida INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre_entrenador TEXT UNIQUE,
                fecha_guardado TEXT
            )
            """
        )

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS pokemones (
                id_pokemon INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT,
                tipo TEXT,
                descripcion TEXT,
                ataque INTEGER,
                defensa INTEGER,
                vida INTEGER,
                nivel INTEGER,
                evolucion INTEGER,
                evoluciones TEXT,
                atrapado INTEGER,
                es_actual INTEGER,
                id_partida INTEGER,
                FOREIGN KEY (id_partida)
                REFERENCES partidas (id_partida)
            )
            """
        )

        conexion.commit()
        return True

    except sqlite3.Error as error:
        print(f"\n[Error] No se pudo crear la base de datos: {error}")
        return False

    finally:
        # finally se ejecuta siempre: asi la conexion se cierra aunque haya error
        if conexion:
            conexion.close()


def obtener_tipo(pokemon):
    for numero in TIPOS:
        nombre, clase = TIPOS[numero]

        if isinstance(pokemon, clase):
            return nombre

    return None


def insertar_pokemon(cursor, pokemon, es_actual, id_partida):
    cursor.execute(
        """
        INSERT INTO pokemones(
            nombre, tipo, descripcion, ataque, defensa,
            vida, nivel, evolucion, evoluciones,
            atrapado, es_actual, id_partida
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            pokemon.nombre,
            obtener_tipo(pokemon),
            pokemon.descripcion,
            pokemon.ataque,
            pokemon.defensa,
            pokemon.vida,
            pokemon.nivel,
            pokemon.evolucion,
            ",".join(pokemon.evoluciones),
            int(pokemon.atrapado),
            es_actual,
            id_partida
        )
    )


def guardar_partida(entrenador):
    conexion = None
    try:
        conexion = sqlite3.connect(RUTA_BDD)
        cursor = conexion.cursor()

        fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        cursor.execute(
            "SELECT id_partida FROM partidas WHERE nombre_entrenador = ?",
            (entrenador.nombre,)
        )

        partida = cursor.fetchone()

        if partida:
            id_partida = partida[0]

            cursor.execute(
                """
                UPDATE partidas
                SET fecha_guardado = ?
                WHERE id_partida = ?
                """,
                (fecha, id_partida)
            )

            cursor.execute(
                "DELETE FROM pokemones WHERE id_partida = ?",
                (id_partida,)
            )

        else:
            cursor.execute(
                """
                INSERT INTO partidas (nombre_entrenador, fecha_guardado)
                VALUES (?, ?)
                """,
                (entrenador.nombre, fecha)
            )
            id_partida = cursor.lastrowid

        insertar_pokemon(cursor, entrenador.pokemon, 1, id_partida)

        for pokemon in entrenador.atrapados:
            insertar_pokemon(cursor, pokemon, 0, id_partida)

        conexion.commit()
        print("\nPartida guardada correctamente en la BDD.")
        return True

    except sqlite3.Error as error:
        # Si algo falla a la mitad, rollback() deshace los cambios a medias
        if conexion:
            conexion.rollback()
        print(f"\n[Error] No se pudo guardar la partida: {error}")
        print("Tu progreso sigue en memoria. Intenta guardar de nuevo.")
        return False

    finally:
        if conexion:
            conexion.close()


def mostrar_partidas():
    conexion = None
    try:
        conexion = sqlite3.connect(RUTA_BDD)
        cursor = conexion.cursor()

        cursor.execute(
            """
            SELECT partidas.id_partida, partidas.nombre_entrenador,
                   partidas.fecha_guardado, pokemones.nombre
            FROM partidas
            INNER JOIN pokemones
            ON partidas.id_partida = pokemones.id_partida
            WHERE pokemones.es_actual = 1
            """
        )

        partidas = cursor.fetchall()

    except sqlite3.Error as error:
        print(f"\n[Error] No se pudieron leer las partidas guardadas: {error}")
        return []

    finally:
        if conexion:
            conexion.close()

    print("\n----PARTIDAS GUARDADAS-----")
    if partidas:
        for partida in partidas:
            print(partida[0], partida[1], partida[2], partida[3])
    else:
        print("No hay partidas guardadas")

    return partidas


def buscar_clase(tipo):
    for numero in TIPOS:
        if TIPOS[numero][0] == tipo:
            return TIPOS[numero][1]
    return None


def cargar_partida(id_partida):
    conexion = None
    try:
        conexion = sqlite3.connect(RUTA_BDD)
        cursor = conexion.cursor()

        cursor.execute(
            """
            SELECT nombre_entrenador
            FROM partidas
            WHERE id_partida = ?
            """,
            (id_partida,)
        )

        resultado = cursor.fetchone()

        if not resultado:
            print("No se encontro la partida")
            return None

        entrenador = Entrenador(resultado[0])

        cursor.execute(
            """
            SELECT nombre, tipo, descripcion, ataque, defensa,
                   vida, nivel, evolucion, evoluciones,
                   atrapado, es_actual
            FROM pokemones
            WHERE id_partida = ?
            """,
            (id_partida,)
        )

        pokemones = cursor.fetchall()

    except sqlite3.Error as error:
        print(f"\n[Error] No se pudo leer la partida: {error}")
        return None

    finally:
        if conexion:
            conexion.close()

    for pokemon in pokemones:
        try:
            nombre = pokemon[0]
            tipo = pokemon[1]
            descripcion = pokemon[2]
            ataque = pokemon[3]
            defensa = pokemon[4]
            vida = pokemon[5]
            nivel = pokemon[6]
            evolucion = pokemon[7]
            # "".split(",") da [""], por eso si esta vacio usamos una lista vacia
            evoluciones = pokemon[8].split(",") if pokemon[8] else []
            atrapado = pokemon[9]
            es_actual = pokemon[10]

            clase = buscar_clase(tipo)
            if clase is None:
                raise ValueError(f"tipo desconocido '{tipo}'")

        except (IndexError, ValueError, AttributeError) as error:
            # Fila incompleta o con datos invalidos: se salta ese Pokemon
            print(f"[Aviso] Se omitio un Pokemon con datos danados ({error}).")
            continue

        nuevo_pokemon = crear_pokemon(
            clase, nombre, descripcion,
            ataque, defensa, vida,
            nivel, evolucion, evoluciones
        )

        nuevo_pokemon.atrapado = bool(atrapado)

        if es_actual == 1:
            entrenador.pokemon = nuevo_pokemon
        else:
            entrenador.atrapados.append(nuevo_pokemon)

    if entrenador.pokemon is None:
        print("[Error] La partida no tiene un Pokemon principal valido.")
        return None

    return entrenador


def iniciar_partida():
    verificar_archivo_bdd()

    if not crear_bdd():
        print("El juego continuara, pero no se podran guardar partidas.")

    partidas = mostrar_partidas()

    if partidas:
        opcion = leer_texto("\nDesea cargar una partida? (s/n): ").lower()

        if opcion == "s":
            # leer_entero() maneja el ValueError si se escriben letras
            id_partida = leer_entero("Ingresa el ID de la partida: ", 1)

            entrenador = cargar_partida(id_partida)

            if entrenador:
                print(f"\nBienvenido de nuevo {entrenador.nombre}!")
                entrenador.pokemon.detallesPokemon()
                return entrenador

            print("Se creara una partida nueva.")

    nombre = leer_texto("\nComo te llamas?: ", permitir_vacio=False)
    pokemon = elegir_pokemon_inicial()

    entrenador = Entrenador(nombre, pokemon)
    guardar_partida(entrenador)

    return entrenador
