from pokemon import PokemonAgua, PokemonFuego, PokemonElectrico, PokemonHierba, PokemonFantasma, PokemonDragon

TIPOS = {
    "1": ("Agua", PokemonAgua),
    "2": ("Fuego", PokemonFuego),
    "3": ("Electrico", PokemonElectrico),
    "4": ("Hierba", PokemonHierba),
    "5": ("Fantasma", PokemonFantasma),
    "6": ("Dragon", PokemonDragon),
}

def crear_pokemon(clase, nombre, descripcion, ataque, 
                  defensa, vida, nivel, evolucion=1, evoluciones = None):
    
    pokemon = clase()
    pokemon.nombre = nombre
    pokemon.descripcion = descripcion
    pokemon.ataque = ataque
    pokemon.defensa = defensa
    pokemon.vida = vida
    pokemon.nivel = nivel
    pokemon.evolucion = evolucion
    pokemon.atrapado = False

    if evoluciones is not None:
        pokemon.evoluciones = evoluciones
    return pokemon

def crear_iniciales():
    squirtle = crear_pokemon(PokemonAgua, "Squirtle", "Tortuga que dispara chorros de agua desde su boca", 45, 60, 110, 1, 1, ["Squirtle", "Wartortle", "Blastoise"])
    charmander = crear_pokemon(PokemonFuego, "Charmander", "La llama de su cola indica su fuerza vital", 60, 40, 100, 1, 1, ["Charmander", "Charmeleon", "Charizard"])
    pichu = crear_pokemon(PokemonElectrico, "Pichu", "Raton electrico bebe que aun no controla su electricidad", 55, 35, 90, 1, 1, ["Pichu", "Pikachu", "Raichu"])
    bulbasaur = crear_pokemon(PokemonHierba, "Bulbasaur", "Lleva una semilla en el lomo que crece con el sol", 50, 50, 120, 1, 1, ["Bulbasaur", "Ivysaur", "Venusaur"])

    return [squirtle, charmander, pichu, bulbasaur]

def elegir_pokemon_inicial():
    iniciales = crear_iniciales()

    while True:
        print("\nAun no tienes Pokemon. Elige uno de los 4 iniciales:")
        numero = 1
        for pokemon in iniciales:
            print(f"{numero}. {pokemon.nombre} ({type(pokemon).__name__})  Ataque {pokemon.ataque}  Defensa {pokemon.defensa}  Vida {pokemon.vida}")
            numero += 1
 
        opcion = input("Elige tu Pokemon: ")

        try:
            indice = int(opcion) - 1

            if indice < 0:
                raise IndexError("indice negativo")

            elegido = iniciales[indice]

        except ValueError:
            print(f"'{opcion}' no es un numero. Escribe un numero del 1 al 4.")
            continue

        except IndexError:
            print("Ese Pokemon no existe. Escribe un numero del 1 al 4.")
            continue

        print(f"\nElegiste a {elegido.nombre}!")
        elegido.detallesPokemon()
        return elegido

def crear_enemigos():
    aegislash = crear_pokemon(PokemonFantasma, "Aegislash", "Espada embrujada que protege a quien considera digno de ser rey", 280, 320, 400, 70, 3)
    salamence = crear_pokemon(PokemonDragon, "Salamence", "Dragon que cumplio su sueno de volar y ahora surca los cielos furioso", 350, 220, 450, 75, 3)
    treecko = crear_pokemon(PokemonHierba, "Treecko", "Pequeno gecko que trepa paredes con las plantas de sus patas", 30, 25, 60, 5, 1)
    poliwag = crear_pokemon(PokemonAgua, "Poliwag", "Renacuajo con una espiral en la panza que se mueve torpe en tierra", 20, 30, 50, 4, 1)

    return [aegislash, salamence, treecko, poliwag]


def crear_enemigo_personalizado(enemigos):
    print("\n--- CREAR POKEMON ENEMIGO ---")
    for numero in TIPOS:
        print(f"{numero}. {TIPOS[numero][0]}")
    print("0. Cancelar")

    opcion = input("Elige el tipo: ")
    if opcion == "0":
        print("Creacion cancelada")
        return

    try:
        clase = TIPOS[opcion][1]
    except KeyError:
        print("Opcion invalida. Escribe un numero del 0 al 6.")
        return

    try:
        nombre = input("Nombre: ")
        if nombre.strip() == "" or nombre.isdigit():
            raise ValueError

        descripcion = input("Descripcion: ")
        if descripcion.strip() == "" or descripcion.isdigit():
            raise ValueError

        ataque = int(input("Ataque (1-1000): "))
        defensa = int(input("Defensa (1-1000): "))
        vida = int(input("Vida (1-1000): "))
        nivel = int(input("Nivel (1-100): "))
    except ValueError:
        print("Error: el nombre y la descripcion deben ser texto (no vacios), y los stats numeros enteros. Creacion cancelada.")
        return

    nuevo = crear_pokemon(clase, nombre, descripcion, ataque, defensa, vida, nivel)
    enemigos.append(nuevo)
    print(f"{nombre} se agrego a la lista de enemigos.")
