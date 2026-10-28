from pokemon import PokemonAgua, PokemonFuego, PokemonElectrico, PokemonHierba, PokemonFantasma, PokemonDragon
from utilidades import leer_entero

TIPOS = {
    1: ("Agua", PokemonAgua),
    2: ("Fuego", PokemonFuego),
    3: ("Electrico", PokemonElectrico),
    4: ("Hierba", PokemonHierba),
    5: ("Fantasma", PokemonFantasma),
    6: ("Dragon", PokemonDragon),
}


def crear_pokemon(clase, nombre, descripcion, ataque, defensa, vida, nivel, evolucion=1):
    pokemon = clase()
    pokemon.nombre = nombre
    pokemon.descripcion = descripcion
    pokemon.ataque = ataque
    pokemon.defensa = defensa
    pokemon.vida = vida
    pokemon.nivel = nivel
    pokemon.evolucion = evolucion
    return pokemon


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

    opcion = leer_entero("Elige el tipo: ", 0, 6)
    if opcion == 0:
        print("Creacion cancelada.")
        return

    clase = TIPOS[opcion][1]
    nombre = input("Nombre: ")
    descripcion = input("Descripcion: ")
    ataque = leer_entero("Ataque (1-1000): ", 1, 1000)
    defensa = leer_entero("Defensa (1-1000): ", 1, 1000)
    vida = leer_entero("Vida (1-1000): ", 1, 1000)
    nivel = leer_entero("Nivel (1-100): ", 1, 100)

    nuevo = crear_pokemon(clase, nombre, descripcion, ataque, defensa, vida, nivel)
    enemigos.append(nuevo)
    print(f"{nombre} fue agregado. Ahora hay {len(enemigos)} enemigos.")