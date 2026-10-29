from pokemones import elegir_pokemon_inicial, crear_enemigos, crear_enemigo_personalizado
from entrenador import Entrenador
from combate import Combate

def mostrar_stats(pokemon):
    print(f"\n{pokemon.nombre}    Ataque: {pokemon.ataque}  Defensa: {pokemon.defensa}  \
          Vida: {pokemon.vida}  Nivel: {pokemon.nivel}  Evolucion: {pokemon.evolucion}")

def menu_individual(pokemon):
    while True:
        print("\n--- Entrenamiento Individual ---")
        print("1. Subir ataque")
        print("2. Subir defensa")
        print("3. Subir vida")
        print("0. Regresar")
        opcion = input("Elige una opcion: ")

        if opcion == "1":
            pokemon.subirAtaque()
        elif opcion == "2":
            pokemon.subirDefensa()
        elif opcion == "3":
            pokemon.subirVida()
        elif opcion == "0":
            return
        else:
            print("Opcion invalida.")
            continue
 
        mostrar_stats(pokemon)

def entrenamiento_personalizado(pokemon):
    print("\n--- ENTRENAMIENTO PERSONALIZADO ---")
    pokemon.ataque = int(input("Nuevo ataque (1-1000): "))
    pokemon.defensa = int(input("Nueva defensa (1-1000): "))
    pokemon.vida = int(input("Nueva vida (1-1000): "))
    pokemon.nivel = int(input("Nuevo nivel (1-100): "))
    pokemon.revisarEvolucion()
 
 
def menu_entrenamiento(pokemon):
    while True:
        print("\n========== ENTRENAMIENTO ==========")
        print("1. Entrenamiento Normal")
        print("2. Entrenamiento Individual")
        print("3. Entrenamiento Intensivo")
        print("4. Entrenamiento Personalizado")
        print("0. Regresar al menu principal")
        opcion = input("Elige una opcion: ")
 
        if opcion == "1":
            pokemon.entrenar()
        elif opcion == "2":
            menu_individual(pokemon)
            continue
        elif opcion == "3":
            pokemon.actualizar()
        elif opcion == "4":
            entrenamiento_personalizado(pokemon)
        elif opcion == "0":
            return
        else:
            print("Opcion invalida.")
            continue
 
        mostrar_stats(pokemon)
 
 
def main():
    print("==================================")
    print("    BIENVENIDO A LA POKEDEX")
    print("==================================")
    nombre = input("Como te llamas? ")
    print(f"\nHola {nombre}!")
 
    mi_pokemon = elegir_pokemon_inicial()
    entrenador = Entrenador(nombre, mi_pokemon)
    enemigos = crear_enemigos()
 
    while True:
        print("\n========== MENU PRINCIPAL ==========")
        print("1. Detalles de mi Pokemon")
        print("2. Hablar Pokemon")
        print("3. Entrenamiento")
        print("4. Combatir")
        print("5. Ver Pokemon Atrapados")
        print("6. Crear Pokemon Enemigo")
        print("7. Salir")
        opcion = input("Elige una opcion: ")
 
        if opcion == "1":
            mi_pokemon.detallesPokemon()
        elif opcion == "2":
            mi_pokemon.hablar()
        elif opcion == "3":
            menu_entrenamiento(mi_pokemon)
        elif opcion == "4":
            Combate(entrenador, enemigos).iniciar()
        elif opcion == "5":
            entrenador.verPokemonsAtrapados()
        elif opcion == "6":
            crear_enemigo_personalizado(enemigos)
        elif opcion == "7":
            print(f"Hasta luego, {nombre}!")
            break
        else:
            print("Opcion invalida. Escribe un numero del 1 al 7.")
 
 
main()
