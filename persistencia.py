import sqlite3
from datetime import datetime

from entrenador import Entrenador
from pokemones import TIPOS, crear_pokemon, elegir_pokemon_inicial

def crear_bdd():
    conexion = sqlite3.connect("pokedex.db")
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
    conexion.close()

def obtener_tipo(pokemon):
    for numero in TIPOS:
        nombre, clase = TIPOS[numero]

        if isinstance(pokemon, clase): #Que es isinstance?
            return nombre

    return None

def guardar_partida(entrenador):
    conexion = sqlite3.connect("pokedex.db")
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
        id_partida = cursor.lastrowid #Que es lastrowid

    pokemon_actual = entrenador.pokemon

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
            pokemon_actual.nombre,
            obtener_tipo(pokemon_actual),
            pokemon_actual.descripcion,
            pokemon_actual.ataque,
            pokemon_actual.defensa,
            pokemon_actual.vida,
            pokemon_actual.nivel,
            pokemon_actual.evolucion,
            ",".join(pokemon_actual.evoluciones),
            int(pokemon_actual.atrapado),
            1,
            id_partida
        )
    )

    for pokemon in entrenador.atrapados:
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
                0,
                id_partida
            )
        )

    conexion.commit()
    conexion.close()

    print("\nPartida guardada correctamente en la BDD.")

def mostrar_partidas():
    conexion = sqlite3.connect("pokedex.db")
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
    print("\n----PARTIDAS GUARDADAS-----")
    if partidas:
        for partida in partidas:
            print(partida[0], partida[1], partida[2], partida[3])
    else:
        print("No hay partidas guardadas")

    conexion.close()
    return partidas

def cargar_partida(id_partida):
    conexion = sqlite3.connect("pokedex.db")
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

    if resultado:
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

        for pokemon in pokemones:
            nombre = pokemon[0]
            tipo = pokemon[1]
            descripcion = pokemon[2]
            ataque = pokemon[3]
            defensa = pokemon[4]
            vida = pokemon[5]
            nivel = pokemon[6]
            evolucion = pokemon[7]
            evoluciones = pokemon[8].split(",")
            atrapado = pokemon[9]
            es_actual = pokemon[10]

            clase = None

            for numero in TIPOS:
                if TIPOS[numero][0] == tipo:
                    clase = TIPOS[numero][1]
                    break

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

        conexion.close()

        return entrenador
    
    else:
        print("No se encontro la partida")
        conexion.close()
        return None

def iniciar_partida():
    crear_bdd()

    partidas = mostrar_partidas()

    if partidas:
        opcion = input("\nDesea cargar una partida? (s/n): ").lower()

        if opcion == "s":
            try:
                id_partida = int(input("Ingresa el ID de la partida: "))

                entrenador = cargar_partida(id_partida)

                if entrenador:
                    print(f"\nBienvenido de nuevo {entrenador.nombre}!" )
                    entrenador.pokemon.detallesPokemon()

                    return entrenador

            except ValueError:
                print("Debes ingresar un ID valido")

    nombre = input("\nComo te llamas?: ")
    pokemon = elegir_pokemon_inicial()

    entrenador = Entrenador(nombre, pokemon)
    guardar_partida(entrenador)

    return entrenador